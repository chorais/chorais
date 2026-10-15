# Work Unit — N7 — Cluster Materialisation Foundations

Status: COMPLETE (2026-10-07, work session N.9 — per system clock; opened and completed under the frozen Batch N baseline, Directive 1; reconciliation not attempted — tranche-level activity, work-model §11)
Unit ID: N7 (charter work-unit ID; sixth unit executed under work-model v1.0)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0
Record location: conversation_history/HITL-3/Batch-N/work-units/N7-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-07 (work session N.9 — per system clock)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N7 — Cluster Materialisation Foundations |
| Charter origin | CR-05, CR-11, O7 (Batch M deferred items routed to the Batch N cluster stream) — predecessor-routed (DECOR.md Routed DECOR Items L63) |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-07, session N.9 — per system clock; ACTIVE → COMPLETE same session) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N7-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.9 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N7 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 L105; cross-verified DECOR.md Work Units L38):

> **N7 — Cluster Materialisation Foundations** (origin: CR-05, CR-11, O7). Deliver: cluster execution architecture; arbitration preparation; consensus preparation; persona-distribution preparation; materialisation strategy; activation criteria. Purpose: prepare cluster cognition — not automatically activate cluster cognition. Any activation work requires separate authority.

### DECOR routing (KNOWN)

DECOR routed row (verified at conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L63, this session):

```text
| docs/design/cognition/m5s4f-decor-reconciliation.md §9 L170–180 (CR-05 / CR-11 / O7) | Cluster cognition stream preparation (arbitration, consensus, persona distribution) | N7 | Adopted — preparation and materialisation planning only; activation NOT APPROVED (N-R3) |
```

Governance ruling N-R3 (DECOR.md L14) binds the unit scope: "Cluster activation is NOT APPROVED (A3). N7 covers preparation and materialisation planning only; the A1 lift of 'no cluster cognition work' explicitly excludes activation. Any activation work requires separate authority."

### A1 standing-pause lift applies (KNOWN — verbatim; contrast with N4/N5)

Unlike the charter-added units N4 and N5 (no A3 grant applies — reasoned configuration), N7 is predecessor-routed and carries applicable standing-pause authority. The A1 lift of the cluster pause, captured verbatim at tranche opening (session-log.md §5 L176–183):

```text
Lift: "no cluster cognition work"

Scope:
Batch N N7 preparation and materialisation work only.

Cluster activation remains separately authorised and is not granted by this lift.
```

(pause source: conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566 — verified at source this session)

Carry-forward that binds this unit (session-log.md §5 L186–190):

```text
Carry Forward:

"no ADR-RX-01 implementation"
```

The lift is scoped to "preparation and materialisation work only" — this unit is the only work the lift authorises for the cluster stream in Batch N, and activation is excluded from its scope by the lift's own text.

### A3 precondition grant applies (KNOWN — verbatim)

N7 is the only remaining unit with an applicable A3 precondition grant. Captured verbatim at tranche opening (session-log.md §5 L218–224):

```text
Cluster materialisation
APPROVED for preparation and materialisation
planning only

Cluster activation
NOT APPROVED
Remains a future authority decision
```

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 L194–201)

### Session direction (KNOWN — this session)

Tech-lead direction (2026-10-07, session N.9): open work session N.9 and select N7 — Cluster Materialisation Foundations; execute under the frozen baseline (Governance Core v1.0, DECOR Model v1.0, Work Model v1.0, Execution Model v1.0 — no methodology modifications, Directive 1); produce N7-work-unit.md and N7_PROCESS_REPORT.md; update session-log.md and FUGUE_BASELINE.md; methodology observations recorded only as FM findings; no reconciliation, ratification, or closure. N6 (Handoff Contract Completion) is deliberately not selected this session and remains available for a later explicit ruling.

### Posture resolution (INFERRED — reasoning stated)

The delivered form of this unit is evidence-derived:

1. **Planning-only documentary form.** The A3 grant bounds delivery to "preparation and materialisation planning only"; the charter states the purpose as "prepare cluster cognition — not automatically activate cluster cognition"; the success criterion (session-log.md §4 L135) is "cluster readiness — cluster cognition foundations are defined; activation criteria are documented; any cluster activation remains explicitly authorised". Defining and documenting foundations IS the deliverable; no runtime code is within the grant. Any cluster-execution, arbitration, or consensus implementation would exceed "planning only" and consume ungranted authority (behavioural-effect boundary, session-log.md §5 L235; N-S8 no speculative implementation).
2. **No certified surface is touched.** The cluster-execution placeholder (`ChorusExecutor`) is fenced off the MVP runtime surface by design (`chorais/chorais/runtime/chorus_executor.py` L6–15; `surface_fence.py` L6–25). Unfencing or extending it is a certified-surface behaviour change requiring separate authority. This unit mutates no runtime, cognition, or parser code.
3. **The foundations record carries no `-contract.md` suffix.** N-R7 reserves that suffix for system contracts accompanying implemented modules (N2/N3/N4/N5 precedent — each contract documented a delivered module's API). N7 delivers no module; applying the suffix would misclassify a planning record as a system contract. First unit to face this classification question; reasoning recorded here.
4. **Grounding-matrix evidence instead of a pytest suite.** No behavioural surface exists to test: the unit delivers documents and a verification derivation. The grounding matrix (`n7-foundations-derivation.py` → `n7-foundations-evidence.json`) verifies every architectural claim against its cited locator; the N2 suite cross-check provides certified-surface non-interference regression. The absence of a pytest suite is a disclosed validation-scope decision (FM-14 lineage), never silent.

### Authority provenance tier

The governing charter is TIER-2 (session-log.md §1 L25 Charter provenance row); N7's specific authority grants are the A1 lift (L176–183) and the A3 cluster-materialisation/activation decisions (L218–224), both captured verbatim at opening.

## 3. Traceability — Five Links

| Link | Reference | Locator |
|---|---|---|
| Charter | Charter unit N7 — deliver: cluster execution architecture; arbitration preparation; consensus preparation; persona-distribution preparation; materialisation strategy; activation criteria (origin CR-05, CR-11, O7) | session-log.md §4 L105 (charter adopted verbatim per A2); DECOR.md L38 |
| DECOR | DECOR-X.9.1 routed row "Cluster cognition stream preparation … Adopted — preparation and materialisation planning only; activation NOT APPROVED (N-R3)"; rulings N-R2 (scope), N-R3 (cluster activation boundary), N-R4 (lifts/carry-forward), N-R5 (inherited constraints), N-R7 (placement) | conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items L63; Governance Rulings L14 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N7-work-unit.md |
| Evidence | Evidence Recovered (§7); grounding matrix and crosscheck outputs to tests/results/HITL-3/Batch-N/ | citations in §7 |
| Reconciliation | PENDING — work-item dispositions (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) assigned by fugue-reconcile at tranche close-out | — |

## 4. Scope

Deliver (charter, verbatim):

- Cluster execution architecture.
- Arbitration preparation.
- Consensus preparation.
- Persona-distribution preparation.
- Materialisation strategy.
- Activation criteria.

In tranche terms: define the foundations on which a future, separately-authorised cluster activation would build — grounded in the surfaces that exist today (chorus orchestration canonical family, fenced ChorusExecutor placeholder, delegation actor model, arbiter skeleton, consensus machinery, cluster IR/models, materialisation precedent) — so that the success criterion ("cluster readiness") is answered with evidence while no runtime surface is mutated and no activation is performed.

Planned delivered form:

1. **Foundations record** — `conversation_history/HITL-3/Batch-N/cluster-materialisation-foundations.md`: one section per charter deliverable (D1–D6), every architectural claim cited with a locator verified this session; activation criteria written as criteria for a future authority decision, never as activation.
2. **Grounding-matrix evidence** — `tests/results/HITL-3/Batch-N/n7-foundations-derivation.py` (read-only) generates `tests/results/HITL-3/Batch-N/n7-foundations-evidence.json`: one entry per claim (claim, file, locator, verification marker, verified flag). All claims must verify; any failure is a contradiction surfaced, never absorbed (N-S6; FM-16 — generated, never hand-typed).
3. **Certified-surface cross-check** — N2 governance-ingress suite re-run (6 passed expected) → `tests/results/HITL-3/Batch-N/n7-session-n2-crosscheck-pytest.txt` (N3/N4/N5 precedent; §16.25.2 lineage — cluster-adjacent regression surfaces stay green).
4. **Disclosed validation scope** — no pytest suite for N7 (rationale in §2 posture item 4 and §11); no chord fixtures (no grammar/behavioural surface is touched).

## 5. Non-Goals

- **Cluster activation** — NOT APPROVED (A3); excluded from the A1 lift scope (L181); N-R3. This unit documents activation criteria; it performs none of them.
- **Any runtime code for cluster execution, arbitration, or consensus** — no module is delivered; the ChorusExecutor fence is not lifted; `cognition/governance/arbiter.py` and consensus surfaces are documented, not extended.
- **ADR-RX / reactive architecture** — carried-forward pause ("no ADR-RX-01 implementation", session-log.md §5 L186–190); reactive boundary C-5 (no arbiter invoked from trigger activation) is recorded, not altered.
- **Memory integration** — memory_outputs consumption, CR-17, DP-3 (charter non-goal).
- **Retirement/consolidation streams** — CR-12, CR-13, CR-06 (tech-lead streams).
- **No mutation of Batch M records or certified surfaces** — Batch M artefacts are read-only evidence sources; the MVP runtime surface (ScenaRuntime, ExecutionEngine, DefaultTraceAuditor) is untouched.
- **No sutarti/ensemble internals assessment** — module families are grounded at existence level; their internal semantics are future-activation territory (recorded as a scope boundary, not an omission).

## 6. Constraints

- A3 planning-only scope binds the delivered form (session-log.md §5 L218–224).
- A1 lift scope excludes activation (L176–183); the cluster-activation pause remains in force (N-R3).
- Activation Default OFF; coverage before activation (inherited governance constraints, DECOR.md L75).
- §16.25.2 deferral semantics (Batch M session-log.md L5317–5330): cluster-adjacent regression surfaces stay green — honoured via the N2 cross-check; cluster considerations surfaced, recorded, never implemented.
- ADR-RX separation mandatory; event/signal substrate outside scope (DECOR.md L76).
- N-S8 — no speculative implementation; pause-and-ask mandatory on behavioural-effect boundary crossings (§5 L235).
- N-series/FM-series separation (Methodology Separation Directive v1.0): methodology observations go to FUGUE_BASELINE.md as FM items, never into this unit.
- M-R3 lineage (no duplication of IR or grammar entities): the foundations record grounds in existing surfaces; it proposes no new IR, grammar, or runtime entities.

## 7. Evidence Recovered

### Identity and routing (KNOWN)

Charter N7 verbatim at session-log.md §4 L105; DECOR work-unit row at DECOR.md L38; routed row at DECOR.md L63 with disposition "Adopted — preparation and materialisation planning only; activation NOT APPROVED (N-R3)"; ruling N-R3 at DECOR.md L14. All verified by direct read this session.

### Authority grants (KNOWN — verbatim, this session)

A1 cluster lift (session-log.md §5 L176–183), carry-forward pause (L186–190), A2 binding context (L194–201), A3 cluster-materialisation and cluster-activation decisions (L218–224) — all read directly at source this session and quoted in §2. Standing pauses restated at §5 L231–235.

### Origin items recovered from Batch M records (KNOWN — verified at source, this session)

The three charter origins, recovered from the TIER-2 source (`docs/design/cognition/m5s4f-decor-reconciliation.md`):

- **CR-05** (§7 L140): "ARBITER resolution vs §16.25.2 — **Deferred** — No cluster/arbiter work performed; remains governed by §16.25.2 → Batch N cluster stream".
- **CR-11** (§7 L146): "Consensus/arbitration activation order — **Deferred** — Neither activated; gate-ordering question remains for a future governance tranche".
- **O7** (§5 L116): "Governance-aware reasoning — **Deferred (partial)** — Loud enforcement proven; consensus/arbitration real-meaning remains future".
- Routing (§9 L177): "Cluster / arbitration / consensus (CR-05/CR-11/O7) → Batch N cluster cognition stream".
- Locator drift disclosed and corrected (N-S6): the initially derived single-line locators (§7 L141/L145, §5 L117, §9 L175) were computed from grep block ranges, not direct reads; direct verification this session established CR-05 at L140, CR-11 at L146, O7 at L116, and the cluster routing row at L177 (block citation "§9 L170–180" in DECOR.md L63 remains the DECOR record's own text — not amended). All four corrected citations were verified by direct read.

The §16.25.2 reference resolves to the Batch M cluster-deferral ruling (conversation_history/HITL-3/Batch-M/session-log.md §16.25.2 L5317–5330, tech lead, 2026-09-30): cluster work is a deferred item; no new cluster-specific implementation or test scenarios during M.4; inherited regression surfaces exercising cluster fan-out through the seam remain binding regression evidence; cluster considerations surfaced are logged deferred, never implemented. The standing-pause origin (§39 L8564–8566) verified verbatim: "Standing pauses remain in force: no Batch N, no ADR-RX-01 implementation, no cluster cognition work, no handoff-contract implementation — each awaits explicit authority."

### Runtime grounding — cluster execution architecture (KNOWN — verified this session)

- **The MVP surface fence**: `chorais/chorais/runtime/chorus_executor.py` L1–18 — `ChorusExecutor` is a placeholder "fenced off from the MVP runtime surface"; class-level `_error = UnsupportedRuntimeSurfaceError(surface="ChorusExecutor", operation="execute", code="runtime.surface.unsupported", message="ChorusExecutor is not supported for the MVP runtime surface", supported_surfaces=("ScenaRuntime", "ExecutionEngine", "DefaultTraceAuditor"))`; `execute()` raises it. Fence semantics: `chorais/chorais/runtime/surface_fence.py` L6–25 — `UnsupportedRuntimeSurfaceError(NotImplementedError)` carrying surface/operation/code/message/supported_surfaces.
- **The chorus-level canonical family exists**: `chorais/chorais/runtime/orchestration/__init__.py` L15–75 (export family) and L208–262 (module map) — `ChorusRuntime`, `ChorusCanonicalForm`, and Canonical/Semantics/ValidationResult triples for annotation, context, expansion, governance, metadata, scena-lowering, scheduling, canonical-hash, deterministic-replay, execution-trace, global-context, governance-enforcement, memory-isolation-propagation, provider-invocation, safety-posture, transition, termination, error-propagation; plus `build_cluster_runtime` and `lower_cluster_to_scena_structure` mapped to the `cluster` module. `chorus_core.py` L1–16 imports `ChorusEffectiveIR` from `chord.ir.types` and the graph-runtime helpers (`topological_sort_graph`, `validate_chorus_runtime_graph`, `build_chorus_execution_trace`).
- **Runtime admissibility already carries cluster dimensions**: `chorais/chorais/runtime/admissibility.py` L1–9 (RAE determines whether "a persona, cluster, assembly, chorus, or scena may execute under a given Runtime Governance Envelope"); L54–58 (`RuntimeCeilings`: `max_cluster_fanout: int = 50`, `max_chorus_concurrency: int = 50`); L190–200 (`RuntimeIdentityEnvelope` carries `cluster_id`, `assembly_id`, `chorus_id`); L762–772 (eight ceiling checks incl. cluster fan-out); L966–989 (chorus-concurrency check with `runtime_ceilings.chorus_concurrency_exceeded`).
- **The delegation actor model names cluster actors**: `cognition/delegation/contracts.py` L108–117 — `ActorType` = PERSONA/CLUSTER/ARBITER; "personas, clusters and arbiters are cognitive actor types; arbiters are specialised adjudicative actors, not a separate runtime mechanism (M.3 arbitration-as-capability finding)". Non-persona actors fail loudly: `cognition/engine/runtime.py` L350–355 (`_resolve_delegation_actor`: "Non-persona actors fail loudly (S7: cluster/arbiter actors are deferred or separately ruled)").
- **The integrated CLI defers cluster actors**: `chorais/chorais/cli/cognition_integration.py` L26–30 — "`--cluster` is not offered: cluster actor execution is deferred (session log §16.25.2) and the bridge's PersonaModel check rejects non-persona actors loudly".
- **The distributed runtime carries a cluster module family** (existence level): `sutarti/cluster/` — adapter, dispatch, execution_runtime, execution_envelopes, envelopes, errors, failover, load_balancing, metadata, node_schema, registry, retry, routing, safety, scheduling, topology, verification (17 modules); `sutarti/mesh/clustering.py`. Internals not assessed in N7 (scope boundary, §5).

### Runtime grounding — arbitration (KNOWN — verified this session)

- **The governance arbiter is a skeleton with implemented policy**: `cognition/governance/arbiter.py` L1–129 (read in full) — `GovernanceAuthorityArbiter` with `evaluate_persona_output` (L28–51) and `evaluate_final_output` (L53–73); authority machinery implemented: `_require_governance_rights` (L75–80 — execution_allowed gate), `_enforce_model_authority` (L82–96 — forbidden_fields), `_apply_policy` (L98–128 — redacted_fields, required/granted output rights). Authoritative contracts cited by the module: `docs/design/chorais/cognition-engine-api.md` and `docs/design/chorais/persona-cognition-engine.md` (both verified to exist this session).
- **Docstring/implementation drift observed (surfaced, not fixed — N-S6)**: the class docstring (L22–25) says "No logic is implemented. All method bodies must raise NotImplementedError()." while the bodies implement governance policy. The same pattern recurs in `cognition/cluster/model.py` L18–21 ("No logic is implemented…") versus implemented `load_from_dict`/`to_dict` (L26–92). Two instances of one drift class; whether the docstrings are stale or the implementations are later additions is UNKNOWN from available records — recorded, not resolved (§8).
- **Deterministic in-runtime arbitration precedent exists**: `chorais/chorais/execution/precedence_engine.py` L1–6 ("Implements deterministic arbitration over evaluator outputs… yielding exactly one authoritative outcome or an escalation state"); `PrecedenceArbitrationEngine` L159–169 ("Deterministic precedence arbitration engine (X.8.6.5)"); `arbitrate` L211–233 (DOMINANT/ESCALATE); `PrecedenceEscalationMetadata` L85–96 (structured escalation: conflicting identities, unresolved surfaces, suppressed candidates).
- **Arbiter contract surfaces exist at the delegation boundary**: golden contracts exercise `ActorType.ARBITER` requests/responses (`tests/golden/test_hitl_3_batch_m_s1_contracts_golden.py` L25–35 FULL_REQUEST, L52–62 FULL_RESPONSE incl. `adjudication_outcomes`, L103–104 serialisation).
- **The arbiter cluster exists in the standard library**: `standard_library/clusters/arbiter/1.0.0/arbiter.chord` (verified to exist; compiles to a ClusterModel — `tests/integration/test_chord_compilation.py` L29–37); namespace resolution `chord/stdlib/loader.py` L14–18/L307–311 ("arbiter@1.0", no namespace); cognition CLI default cluster reference `arbiter@1.0` (`cognition/cli/main.py` L47–48).
- **The reactive boundary holds**: `cognition/context/trigger_activation.py` L27–31 (C-5): "fired actions are record-only directive echoes; nothing is dispatched, no arbiter is invoked, veto/escalate never execute".

### Runtime grounding — consensus (KNOWN — verified this session)

Existing consensus machinery is registry/federation-scoped (not cognition-output-scoped):

- `chorais/chorais/execution/distributed_registry_conflict_resolver.py` L34–53 — `ConflictResolutionStrategy` incl. `CONSENSUS = "consensus"` ("Require consensus; fail if not achievable") and `ConflictResolutionResult.REQUIRES_QUORUM`; strategy dispatch L77–87; `_resolve_consensus` L172–182 (all entries identical); `_resolve_majority_vote` → REQUIRES_QUORUM when no majority (L167–169).
- `chorais/chorais/execution/distributed_registry_consistency_contract.py` L180–190 `compute_registry_consensus_hash` (canonical hash across nodes, deterministic ordering); L210–219 `detect_registry_divergence`.
- `chorais/chorais/execution/evaluators/federation.py` L643–659 `validate_distributed_federation` (minimum_trust=4, require_consensus_posture — mixed postures are violations).
- `chorais/chorais/execution/federation_metadata_bridge.py` L518–547 `validate_distributed_federation_trust` (minimum_consensus_trust=4).
- `chorais/chorais/routing/distributed_router.py` L77–83 — default `registry_conflict_strategy="consensus-required"`; `routing/route_registry_bridge.py` L71–92 (`RegistryConsistencyReport.consensus_token`), L159–179 (sha256 consensus token computation).

### Runtime grounding — persona distribution (KNOWN — verified this session)

- **Declared distribution surfaces**: `chord/ir/types.py` L502–512 `ClusterIR` (cognition/config/identity/governance/compatibility/inheritance as `dict[str, ValueIR]`, profile_refs, inheritance); `cognition/engine/contracts.py` L38–48 `ClusterModel` — `persona_ids: Sequence[str] | None`, `weights: Mapping[str, float] | None` — the declared persona-distribution hook; `cognition/cluster/model.py` L14–92 `ClusterDefinition` loader validating cluster_id/version/cognition/config and optional weights/persona_ids/hooks_config/memory_spec/governance_spec/metadata.
- **Cluster language surfaces are unified (Batch M lineage)**: `spec/chord.ebnf` L323–327 `ClusterCognitionDecl`/`ClusterConfigDecl` ≡ `chord/grammar/Chord.g4` L288–296 `clusterCognitionDecl`/`clusterConfigDecl` (EBNF ≡ G4; C-Q2 ruling lineage, Batch M session-log L488–493).
- **Five standard-library clusters exist**: `standard_library/clusters/{arbiter,divergent_explorer,mediator,outcome_reviewer,synthesiser}/1.0.0/*.chord` (verified by directory listing this session).
- **The certified persona materialisation precedent**: Batch M executed 16 personas × 22 scenarios × 2 models and certified them (O1, m5s4f-decor-reconciliation.md §5 L111); the per-cell layout is `tests/results/HITL-3/Batch-M/materialisations-f/model-b/outputs.<scenario>/<persona>/response.txt` (verified this session; model-partitioned, scenario-partitioned, persona-partitioned).
- **The orchestration root maintains frozen persona bundles**: `ensemble/` — `personas/` (bundles, adapters, loader), `freeze_manifest_x10.json` (top-level keys verified: compatibility, files, namespace, provenance, schema_version, version).

### Materialisation and activation precedent (KNOWN — verified this session)

- Batch M M.5.1 persona materialisation recorded canonical materialisation semantics with derivation rules (Batch M session-log.md §19 L6434+); materialisation matrices recorded per phase (`tests/results/HITL-3/Batch-M/materialisation-matrix.md`, `matrix-d6.json`).
- Batch M produced an activation-criteria artefact for trigger activation (D-5): `tests/results/HITL-3/Batch-M/m5s4d5-activation-acceptance-criteria.json` (verified to exist) — an in-repo precedent for "activation criteria" as an evidence-backed artefact form.

### Observed drift and definitional clarifications (KNOWN — recorded to prevent mis-citation, N-S6)

- **Skeleton-docstring drift (×2)**: `cognition/governance/arbiter.py` L22–25 and `cognition/cluster/model.py` L18–21 both declare "No logic is implemented. All method bodies must raise NotImplementedError()." while their bodies implement validation/policy logic. Surfaced in §7; dispositioned at §8 (mutation requires authority; classification of the drift cause is UNKNOWN).
- **Three senses of "cluster" coexist** and must not be conflated: (1) the **cognitive-actor cluster** — a bundle of personas executed as one delegated actor (`ActorType.CLUSTER`, `ClusterModel.persona_ids`, `cluster>cognition/config` declarations, `standard_library/clusters/*.chord`); (2) the **chorus-graph cluster fragment** — the `Cluster ::= "{" { "requires" StringLiteral } "}"` graph-declaration fragment unified under the canonical grammar per M-R2/C-Q2 (Batch M session-log L473–493; the M.0 correction that the live fragment is `PersonaCapabilitiesBody`-adjacent, Batch M session-log L254–262); (3) the **distributed-runtime cluster** — node/mesh execution topology in `sutarti/cluster/` + `sutarti/mesh/` (runtime CLI per C-Q2, not grammar). The foundations record uses "cluster" in sense (1) unless explicitly qualified.
- **"ARBITER" vs "arbitration"**: CR-05 concerns ARBITER resolution (the adjudicative actor) versus §16.25.2; the `PrecedenceArbitrationEngine` (X.8.6.5) is a distinct, existing deterministic precedence mechanism over evaluator signals — related machinery, not the cluster-arbiter path. Both are recorded; neither is conflated.

### Inference (INFERRED — reasoning stated)

1. **The delivered form is planning-only** (reasoning in §2 posture).
2. **The activation gap is the wiring, not the vocabulary**: the canonical/scheduling/governance surfaces, actor model, ceiling dimensions, IR/model/grammar surfaces, and consensus machinery already exist; what does not exist is any unfenced cluster-execution path through the MVP runtime (ChorusExecutor raises `runtime.surface.unsupported`; non-persona actors fail loudly at the delegation resolver). Inference: a future activation is primarily an authority-gated integration event, not a green-field build — grounded in every locator above.
3. **CR-11's gate-ordering question is an input to the future activation decision, not resolvable in N7**: neither consensus nor arbitration was activated in Batch M (CR-11 text); ordering them requires authority N7 does not hold. The activation criteria (foundations record §7) record it as a required input.

### Delivered form and verification outcomes (KNOWN — this session)

- **Foundations record delivered:** conversation_history/HITL-3/Batch-N/cluster-materialisation-foundations.md — §0 purpose/boundary, §1 definitional clarifications (three cluster senses; ARBITER vs arbitration), §2–§7 the six charter deliverables D1–D6, §8 drift/open items, §9 evidence index, §10 standing pauses. No `-contract.md` suffix (reasoning §2 posture item 3).
- **Grounding matrix:** tests/results/HITL-3/Batch-N/n7-foundations-derivation.py (read-only) generated n7-foundations-evidence.json — **52/52 claims verified** (`all_verified: true`), run transcript n7-foundations-derivation-output.txt. Iteration disclosed honestly: run 1 = 31/52; the 21 failures were two systematic verification-script defects, not claim defects — (a) citation-display vs on-disk path convention (`chorais/chorais/…` record form vs `chorais/…` filesystem form) and (b) four m5s4f single-line locators derived from grep block ranges instead of direct reads (corrected: CR-05 L140, CR-11 L146, O7 L116, routing L177 — disclosed §2/§7/§12); run 2 = 51/52 (the cli-cluster-deferral marker spans a source line wrap; the check was normalised to whitespace-insensitive comparison); run 3 = 52/52. Each correction was verified at source before encoding (N-S6; the failure mode is recorded as an FM candidate — derived locators are ranges, not line numbers).
- **Certified-surface cross-check:** N2 governance-ingress suite re-run — 6/6 passed → tests/results/HITL-3/Batch-N/n7-session-n2-crosscheck-pytest.txt (N3/N4/N5 precedent; §16.25.2 cluster-adjacent regression surfaces green).
- **Disclosed validation scope:** no pytest suite (no behavioural surface exists — §2 posture item 4) and no chord fixtures; the substitutes are the grounding matrix (claim-level verification) and the N2 cross-check (certified-surface non-interference). Never silent (FM-14 lineage).

### Unknowns (UNKNOWN)

1. **The future activation authority itself** — by design: "Remains a future authority decision" (A3, verbatim).
2. **The cause/intent of the skeleton-docstring drift** — whether docstrings are stale or implementations are later additions; not determinable from available records.
3. **The live green status of the inherited cluster-adjacent regression surfaces at a future activation time** — §16.25.2 defines which surfaces are binding regression evidence; their status at activation is a future-verification question (the N2 cross-check executed this session covers the Batch N certified-surface slice only).

## 8. Decision — Foundations-Record Promotion and Drift Disposition (RESOLVED BY RECORDED RECOMMENDATION — carried to tranche reconciliation)

Two non-gating forks rode through completion OPEN (work-model §5/§11; N3/N4/N5 precedent) and were resolved post-completion by recorded tech-lead recommendation (2026-10-07, session N.9; rulings recorded in session-log.md §6 N.9). The recommendations are reconciliation-stage observations carried forward to tranche reconciliation — not execution tasks. The original fork records are retained below as historical context.

**D1 — Foundations-record promotion.** Whether `cluster-materialisation-foundations.md` should, after tranche close-out, be promoted into `docs/design/` (an approval-gated area per N-R7) as a standing architecture input to the future cluster-activation decision, or remain a Batch N programme record cited from the tranche. Options recorded; decision authority: Tech Lead. No promotion is attempted in N7.

**Resolution (tech lead, 2026-10-07, recorded substantially as issued):**

- **Subject:** cluster-materialisation-foundations.md.
- **Decision:** do not promote the foundations record into `docs/design/` during Batch N execution.
- **Rationale:** the foundations record is currently tranche-scoped evidence, programme-record material, unreconciled, and unratified. Promotion into `docs/design/` is a ratification-stage activity rather than an execution-stage activity.
- **Recommendation:** carry the foundations record unchanged as a Batch N programme record until tranche reconciliation. At reconciliation, evaluate completeness, continuing relevance, and consistency with final tranche outcomes. If accepted through reconciliation and subsequent ratification, recommend promotion into `docs/design/` as an authoritative design artefact.
- **No mutation authorised at this time** — `docs/design/` is not modified.

**D2 — Skeleton-docstring drift disposition.** Whether the "No logic is implemented" docstrings (`arbiter.py` L22–25; `cluster/model.py` L18–21) should be corrected in a future authority-scoped mutation (documentation alignment on certified cognition surfaces), or left as-is with this record as the authoritative observation. No mutation occurred in N7; the drift is recorded, never absorbed.

**Resolution (tech lead, 2026-10-07, recorded substantially as issued):**

- **Subject:** the skeleton-docstring drift identified during N7 — documentation states "No logic is implemented" while executable policy logic exists.
- **Decision:** do not correct during Batch N execution.
- **Rationale:** the drift was successfully identified, evidenced, and recorded; the objective of Batch N is to execute under the frozen baseline and preserve governance evidence. Correcting the drift now would mutate recorded surfaces, remove a useful reconciliation datapoint, and blur the distinction between execution and reconciliation activities.
- **Recommendation:** leave the drift recorded exactly as observed. Disposition shall be determined during tranche reconciliation; permitted reconciliation outcomes include RECORDED, DEFERRED, and REPAIR REQUIRED.
- **No documentation mutation is authorised during Batch N** — the affected docstrings (`cognition/governance/arbiter.py` L22–25; `cognition/cluster/model.py` L18–21) are not modified.

## 9. Risks

| # | Risk | Assessment | Status |
|---|---|---|---|
| R1 | Three-sense "cluster" collision produces a confused foundations record | Mitigated: §7 definitional clarifications; the record qualifies every usage | MITIGATED (documented) |
| R2 | Foundations drift — cited code evolves after this record is written | Mitigated: grounding-matrix JSON with verification markers is re-runnable; any future mismatch is detectable by re-running the derivation | MITIGATED (re-runnable evidence) |
| R3 | Skeleton-docstring drift misleads future implementers into "skeleton-only" assumptions | Surfaced: §7/§8 D2; standing observation; correction is authority-gated | DOCUMENTED (standing) |
| R4 | Activation-criteria section read as authorising activation | Mitigated: criteria are framed as inputs to a future authority decision; standing pauses restated in the record §10; A3/N-R3 cited | MITIGATED (framing + citations) |
| R5 | Reconciliation classification uncertainty — a documentary unit's deliverables may not map cleanly onto implementation-oriented dispositions | Flagged for fugue-reconcile: the foundations record, grounding matrix, and crosscheck are the recorded outputs; classification at close-out is reconcile's act | FLAGGED (for reconciliation) |
| R6 | Scope-interpretation — "cluster execution architecture" read as requiring new architecture authoring beyond grounding | The record grounds exclusively in existing surfaces (M-R3 lineage); the interpretation is recorded in §4 and flagged for reconciliation review alongside N1's scope-interpretation flag | FLAGGED (for reconciliation) |

## 10. Expected Outputs

| # | Output | Evidence |
|---|---|---|
| O1 | Foundations record covering charter deliverables D1–D6 | conversation_history/HITL-3/Batch-N/cluster-materialisation-foundations.md |
| O2 | Grounding-matrix evidence (generated, not hand-typed) | tests/results/HITL-3/Batch-N/n7-foundations-derivation.py → n7-foundations-evidence.json |
| O3 | Certified-surface cross-check (N2 suite re-run) | tests/results/HITL-3/Batch-N/n7-session-n2-crosscheck-pytest.txt |
| O4 | §8 open decisions recorded (D1, D2) | this work unit §8 |
| O5 | Drift observations surfaced (skeleton docstrings ×2) | §7; foundations record §8 |
| O6 | Disclosed validation scope (no pytest suite; no fixtures; rationale) | §2 posture item 4; §11 |

Disposition (2026-10-07, session N.9): **O1–O6 DELIVERED** with the evidence cited in the table (foundations record; 52/52 grounding matrix; 6/6 crosscheck; §8 D1/D2 recorded; drift surfaced §7/§8; validation scope disclosed).

## 11. Evidence Requirements

- Every architectural claim in the foundations record carries a locator verified this session (N-S6); the grounding matrix re-verifies all claims mechanically and its JSON is generated from the verification run, never hand-typed (FM-16).
- The N2 cross-check transcript is recorded under tests/results/HITL-3/Batch-N/ (N-S1).
- Validation-scope disclosure: N7 runs no behavioural suite because it delivers no behavioural surface — the disclosed substitutes are the grounding matrix (claim-level verification) and the N2 cross-check (certified-surface non-interference). Electing not to fabricate a token suite is itself the disclosure (FM-14 lineage).
- No Batch M artefact and no runtime/cognition/parser file is modified; the only writes are this work unit, the foundations record, the derivation script, its generated JSON, the cross-check transcript, and the governance records (session log, FUGUE_BASELINE) — all inside the tranche's recorded-output scope.

## 12. Session Linkage and Mutation Record

**Opening mutation record (session N.9, 2026-10-07 — per system clock):** Work unit created under the frozen baseline (Directive 1; work-model v1.0). Authority established: charter N7 (session-log.md §4 L105; DECOR.md L38/L63 — predecessor-routed, CR-05/CR-11/O7); A1 cluster lift scoped "preparation and materialisation work only" with activation excluded (session-log.md §5 L176–183, verified at source); A3 "Cluster materialisation APPROVED for preparation and materialisation planning only / Cluster activation NOT APPROVED" (L218–224, verbatim); A2 binding context (L194–201). Posture resolved INFERRED: planning-only documentary form; no runtime code; no `-contract.md` suffix (reasoning recorded, §2). Evidence recovered: origin items (CR-05/CR-11/O7) at m5s4f-decor-reconciliation.md §5 L117/§7 L141/L145/§9 L175; §16.25.2 ruling at Batch-M session-log.md L5317–5330; pause origin §39 L8564–8566; runtime grounding across chorus/orchestration/admissibility/arbiter/precedence/consensus/cluster-IR/materialisation surfaces (all locators verified by direct read this session). Status set ACTIVE. Locator correction (same session, disclosed): the four m5s4f single-line locators in this record were initially derived from grep block ranges and corrected by direct read — CR-05 §7 L141→L140, CR-11 §7 L145→L146, O7 §5 L117→L116, routing §9 L175→L177 (see §7 disclosure). Status remains ACTIVE.

**Completion mutation record (session N.9, 2026-10-07 — per system clock):** Work unit completed under the frozen baseline (work-model §11; Directive 1). Delivered: foundations record cluster-materialisation-foundations.md (§0–§10; no `-contract.md` suffix — reasoning §2 posture item 3); grounding-matrix evidence n7-foundations-evidence.json generated by n7-foundations-derivation.py (52/52 claims verified, `all_verified: true`; three-run iteration disclosed in §7); N2 certified-surface cross-check 6/6 (n7-session-n2-crosscheck-pytest.txt). Disclosed validation scope: no pytest suite, no fixtures (§2 posture item 4; §11). Status changes: §9 unchanged (R1–R4 mitigated/documented; R5/R6 flagged for reconciliation — standing); §10 O1–O6 dispositioned DELIVERED; §8 D1/D2 remain OPEN (non-gating, ride through completion per work-model §5/§11 — N3/N4/N5 precedent). RECONCILED not attempted: reconciliation is assigned by fugue-reconcile at tranche close-out and §8 D1/D2 remain OPEN — forcing the transition would violate the work-model closure rule (§11). Status ACTIVE → COMPLETE (three-point sync header/§1/§12, FM-1).

**Post-completion resolution record (session N.9, 2026-10-07 — per system clock):** Tech-lead recommendations received for §8 D1 and D2 and applied **as recorded recommendations only** (reconciliation-stage observations carried forward to tranche reconciliation — not execution tasks). D1: no promotion of cluster-materialisation-foundations.md into `docs/design/` during Batch N execution; the record is carried unchanged as a Batch N programme record until tranche reconciliation, where completeness, continuing relevance, and consistency with final tranche outcomes are evaluated — if accepted through reconciliation and subsequent ratification, promotion into `docs/design/` as an authoritative design artefact is recommended. D2: the skeleton-docstring drift (`cognition/governance/arbiter.py` L22–25; `cognition/cluster/model.py` L18–21) is left recorded exactly as observed; disposition is determined during tranche reconciliation with permitted outcomes RECORDED / DEFERRED / REPAIR REQUIRED; no documentation mutation authorised during Batch N. §8 D1/D2 status: OPEN → RESOLVED BY RECORDED RECOMMENDATION (carried to reconciliation); original fork records retained as historical context. Constraints honoured: no `docs/design/`, implementation-file, or docstring modification; no new work unit created; no FM item created; no baseline-model change authorised. Status remains COMPLETE; RECONCILED remains not attempted (tranche-level activity — the D1/D2 reconciliation-stage dispositions are inputs to fugue-reconcile, not pre-dispositions).