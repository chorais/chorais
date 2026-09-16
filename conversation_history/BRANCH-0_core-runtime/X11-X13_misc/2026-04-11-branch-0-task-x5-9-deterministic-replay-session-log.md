# X.5.9 Tranche Session Log — Deterministic Replay, Canon Confidence, and Runtime Provenance

**Tranche:** X.5.9  
**Status:** Preamble Accepted and Session Log Initialized  
**Date:** 2026-04-11  
**Context:** Transition from runtime governance enforcement completeness (X.5.8 + X.5.8.8.x closure) to deterministic replay, canon confidence, and provenance proof surfaces.

---

## Tranche Preamble Summary

X.5.9 is the determinism and replay tranche.  
X.5.8 answered runtime governance enforceability. X.5.9 must prove runtime governance reproducibility.

Primary outcome shift:
- X.5.8: runtime governance is enforced.
- X.5.9: governed execution is reproducible, attributable, and canonically provable.

Three foundational capability pillars for X.5.9:
1. Deterministic Replay Contract (DRC)
2. Canon Confidence Framework (CCF)
3. Runtime Provenance Chain (RPC)

Entry condition accepted:
- X.5.8.8 alignment closure complete.
- X.5.8.8.1 implementation tightening complete.
- X.5.8.8.2 execution-driven test expansion complete.

---

## Initial GC Thoughts

1. X.5.9 is a proof tranche, not a new-governance-rules tranche.
- Runtime semantics should be reused from X.5.8.
- New work should formalize replay invariants and deterministic evidence.

2. Replay equivalence must be explicitly typed.
- Must define exact equality domains (decisions, diagnostics, audit events, overlays, outcomes).
- Must define tolerated differences (if any) and canonical normalization rules.

3. Provenance cannot be partial.
- Identity chain, governance chain, operational chain, and restart/lowering/per-drift chain must serialize to canonical bundles.
- Provenance serialization must support deterministic hashing and replay verification.

4. Canon confidence must be operationally actionable.
- Should not be a decorative score.
- Must map to governance approvals, risk thresholds, and regression gates.

5. Concurrency determinism is a tranche-critical risk.
- Deterministic replay must hold for parallel evaluation and replay harness execution.
- Concurrency non-determinism must reduce confidence score and fail determinism gates.

---

## Initial DECOR Analysis

### Design Decisions

1. Deterministic Replay Contract as top-level governance invariant.
- Replay equivalence becomes mandatory for governed execution claims.
- DRC attaches to existing runtime governance artifacts (EffectiveIR hash, RGE hash, identity model).

2. Canon Confidence as first-class governance signal.
- CCF score and thresholds must be explicit and reproducible.
- Confidence derivation must be deterministic from replay/provenance evidence.

3. Runtime Provenance Chain as canonical artifact.
- Provenance includes identity, governance decisions, operational lifecycle, and final outcomes.
- Canonical serialization and hashing required.

4. Replay harness is required infrastructure, not optional tooling.
- Must provide deterministic provider/operational simulation and reproducible restart/lowering/drift transitions.

5. Execution-driven goldens are mandatory acceptance surfaces.
- Fixture parity alone is insufficient.
- Replay and provenance outputs must be compared against canonical goldens.

### Design Extensions

1. Confidence-aware governance policy gates.
- Approvals and risk workflows can require minimum confidence thresholds.

2. Provenance portability.
- Canonical bundles can support external audit/compliance and long-horizon forensics.

3. Replay-driven incident response.
- Deterministic replay of failed paths enables exact reproduction of governance and operational decisions.

4. Deterministic concurrency model.
- Replay harness can enforce canonical ordering/normalization of concurrent event streams.

5. Regression confidence baseline.
- CI can compare confidence deltas and replay divergence against golden baselines.

### Design Considerations

1. Replay equivalence granularity.
- Must specify field-level equality for diagnostics, events, overlays, and outcomes.

2. Canonical time and identity handling.
- Need deterministic timestamp and UUID conventions for replay artifacts.

3. Provider simulation fidelity.
- Simulation must be deterministic but still representative of operational behavior classes.

4. Retry/backoff/stasis replay semantics.
- Must be deterministic and reversible for replay checks.

5. Drift/lowering replay semantics.
- Permission drift and scena lowering transitions must be reproducibly encoded.

6. Confidence degradation semantics.
- Must define deterministic reasons and magnitudes for confidence loss.

### Design Opportunities

1. Compliance-grade runtime attestations.
- Provenance bundle + confidence score can serve as attestable evidence.

2. Deterministic governance regression harness.
- Replay-driven goldens can become long-lived guardrails for runtime evolution.

3. Replay-indexed observability.
- Runtime traces can link directly to canonical replay scenarios and confidence outcomes.

4. Governance quality scoring.
- Confidence can quantify replay quality and determinism quality over time.

5. Multi-tenant trust isolation evidence.
- Identity and governance lineage can prove boundary continuity.

### Design Risks

1. Hidden non-determinism in concurrency paths.
- Parallel event ordering or mutable shared state can break replay equivalence.

2. Under-specified equivalence contracts.
- Ambiguous equality rules can create false positives/negatives in replay checks.

3. Overfitting simulation models.
- Harness could pass goldens while diverging from real runtime conditions.

4. Provenance inflation.
- Overly verbose chains may become expensive to store/compare.

5. Confidence scoring drift.
- If scoring rules are not stable/versioned, confidence loses governance value.

6. Cross-version replay ambiguity.
- Need explicit version boundaries for replay compatibility.

7. Incomplete operational-class mapping.
- Missing error categories can undermine deterministic failure reproduction.

---

## Planned Ticket Structure

| Ticket | Title | Scope | Dependencies |
|--------|-------|-------|---|
| X.5.9.0 | Deterministic Replay Contract (DRC) | Define replay invariants, equivalence contract, replay requirements | X.5.8.8.x |
| X.5.9.1 | Canon Confidence Framework (CCF) | Define score model, thresholds, governance integration | X.5.9.0 |
| X.5.9.2 | Runtime Provenance Chain (RPC) | Define canonical provenance model and chain semantics | X.5.9.0 |
| X.5.9.3 | Replay Harness Architecture | Define deterministic replay engine architecture and contracts | X.5.9.0, X.5.9.2 |
| X.5.9.4 | Deterministic Operational Simulation | Define retry/backoff/stasis deterministic simulation surfaces | X.5.9.3 |
| X.5.9.5 | Deterministic Provider Simulation | Define deterministic provider selection and behavior simulation | X.5.9.3 |
| X.5.9.6 | Identity-Aware Replay Semantics | Define replay rules for initiator/owner/execution identity | X.5.9.2, X.5.9.3 |
| X.5.9.7 | Restart & Scena-Lowering Replay Semantics | Define replay of restart/lowering/permission drift | X.5.9.3, X.5.9.4, X.5.9.6 |
| X.5.9.8 | Provenance Bundle Serialization | Define canonical serialization + hashing for provenance bundles | X.5.9.2 |
| X.5.9.9 | Replay-Driven Golden Tests | Define golden suite for replay correctness and equivalence | X.5.9.0-X.5.9.8 |
| X.5.9.10 | Concurrency Determinism Tests | Define concurrent replay tests and determinism guarantees | X.5.9.3-X.5.9.9 |
| X.5.9.11 | Documentation & Governance Integration | Integrate replay/provenance/confidence into governance surfaces | X.5.9.0-X.5.9.10 |

---

## Key Questions for X.5.9.0 Intake

1. Replay equivalence strictness:
- Must audit event timestamps be exact or canonicalized by deterministic transform?

2. Confidence score range and semantics:
- Is confidence normalized to [0,1], [0,100], or discrete bands?

3. Confidence gating policy:
- Which workflows require threshold pass (approvals, deploy, audit export, CI)?

4. Provenance bundle canonical format:
- JSON canonicalization only, or additional typed schema and versioning envelope?

5. Replay incompatibility handling:
- How should cross-version replay incompatibilities be surfaced and scored?

6. Concurrency event ordering:
- Is canonical ordering deterministic by key/phase/index, or by causal graph normalization?

7. Operational simulation contract:
- Which operational classes must be simulated in tranche baseline (network/provider/rate-limit/timeout/memory)?

---

## X.5.8 Carryover Constraints (Non-Deferred, Binding Inputs)

1. Identity model baseline from X.5.8.5 remains authoritative:
- initiator identity immutable
- owner identity mutable
- effective execution identity configurable

2. Runtime admissibility and ceiling/provider enforcement semantics from X.5.8.8.1 remain authoritative.

3. Execution-driven test strategy from X.5.8.8.2 is required baseline for replay and provenance tests.

---

## Forward-Deferred Items (Not in X.5.9 Core Unless Explicitly Pulled In)

1. Pre-X.5.8 backward compatibility migration policy finalization.
2. Runtime performance target/policy closure for admissibility overhead.

---

## Tranche Invariants

1. Deterministic Replay Invariant:
- Same canonical inputs must produce equivalent governance decisions and outcomes.

2. Provenance Completeness Invariant:
- All identity/governance/operational lifecycle transitions must be captured in canonical provenance chain.

3. Confidence Determinism Invariant:
- Canon confidence must be reproducible from canonical replay/provenance evidence.

4. Concurrency Determinism Invariant:
- Parallel replay must preserve deterministic equivalence under canonical normalization.

5. Governance Integrity Invariant:
- Replay must not relax runtime governance semantics established in X.5.8.

---

## Next Steps

- [x] X.5.9 preamble accepted and session log initialized.
- [x] Initial DECOR framing recorded.
- [ ] X.5.9.0 intake and contract formalization.
- [ ] Define replay equivalence contract fields and canonicalization rules.
- [ ] Define canon confidence scoring baseline and thresholds.
- [ ] Define provenance chain schema draft.
- [ ] Define replay harness boundary and deterministic simulation scope.

---

## X.5.9.0 Intake and Reconciliation

### 2026-04-11 16:20 - Ticket Intake - X.5.9.0
- Status: Accepted with full GC implementation
- Request summary: Define Deterministic Replay Contract (DRC) and foundational Python structural types for replay context/result/equivalence, identity chain, provenance bundle, simulation plan, replay failure, and canon confidence scaffolding; add serialization and hashing contracts and initial runtime replay spec page.
- Dependencies confirmed: X.5.8.8.x closure complete; runtime governance model and execution-driven validation baseline available.
- Planned implementation slice: create foundational replay contract module in runtime package, add canonical serialization/hash helpers, add runtime spec page, and add focused validation test.

### 2026-04-11 16:20 - Implementation Delta - X.5.9.0
- New foundational runtime module:
	- `chorais/runtime/replay_contract.py`
- Structural contract types implemented:
	- Replay context/result/equivalence:
		- `ReplayContext`
		- `ReplayResult`
		- `ReplayMismatchDomain`
		- `ReplayMismatch`
		- `ReplayEquivalenceReport`
	- Identity/provenance:
		- `CanonicalTimestamp`
		- `IdentityRef`
		- `OwnershipEvent`
		- `ExecutionIdentityEvent`
		- `IdentityChain`
		- `ProvenanceBundle`
	- Chains and snapshots:
		- `GovernanceDecision`, `GovernanceDecisionChain`
		- `OperationalEvent`, `OperationalEventChain`
		- `RestartEvent`, `RestartEventChain`
		- `LoweringEvent`, `LoweringEventChain`
		- `ProviderSelectionEvent`, `ProviderSelectionChain`
		- `CeilingStateSnapshot`
		- `ScenaStateSnapshot`
	- Replay simulation plan:
		- `RetrySchedule`
		- `BackoffSchedule`
		- `StasisWindow`
		- `ProviderSimulationEvent`
		- `ProviderSimulationPlan`
		- `ReplaySimulationPlan`
	- Canon confidence scaffolding:
		- `CanonConfidenceFactor`
		- `CanonConfidenceDegradation`
		- `CanonConfidenceScore`
	- Replay failure types:
		- `ReplayFailureType`
		- `ReplayFailure`
- Canonical serialization and hashing helpers implemented:
	- `canonical_json_bytes(payload)`
	- `canonical_json(payload)`
	- `canonical_hash(payload)`
	- `hash_effective_ir(payload)`
	- `hash_runtime_governance_envelope(payload)`
	- `hash_provenance_bundle(bundle)`
- New runtime spec page created:
	- `docs/specs/runtime/replay-contract.md`
	- Includes invariants, equivalence domains, dataclass contract inventory, canonical serialization rules, hashing contract, and replay-safe semantics (contract layer only).
- New focused validation test created:
	- `tests/runtime_validation/test_replay_contract_x590.py`
	- Validates deterministic canonical JSON/hash stability and foundational structural contracts.

### 2026-04-11 16:20 - Validation Delta - X.5.9.0
- Static validation:
	- No errors in `chorais/runtime/replay_contract.py`
	- No errors in `docs/specs/runtime/replay-contract.md`
	- No errors in `tests/runtime_validation/test_replay_contract_x590.py`
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_replay_contract_x590.py -q`
	- Result: 4 passed.

### 2026-04-11 16:20 - Reconciliation Note - X.5.9.0
- Baseline match/delta: Foundational DRC and type substrate implemented and documented as structural contracts, ready for X.5.9.1/X.5.9.2/X.5.9.3 dependency usage.
- Intentional divergence: None.
- Residual gap: Behavioral replay execution semantics remain correctly deferred to X.5.9.3+ per roadmap.
- Next action: proceed to X.5.9.1 (Canon Confidence Framework).

---

## X.5.9.1 Intake and Reconciliation

### 2026-04-11 16:45 - Ticket Intake - X.5.9.1
- Status: Accepted with full GC implementation
- Request summary: Define and implement Canon Confidence scoring model and deterministic scoring function, wire score into replay equivalence and provenance surfaces, add deterministic tests for key degradation scenarios, and document the model.
- Dependencies confirmed: X.5.9.0 foundational replay contracts complete; X.5.8.8.x runtime governance closure complete.
- Planned implementation slice: add canon confidence module, update provenance contract to carry optional confidence, add deterministic synthetic tests, and update replay/canon-confidence specs.

### 2026-04-11 16:45 - Implementation Delta - X.5.9.1
- New scoring module created:
	- `chorais/runtime/canon_confidence.py`
- Implemented deterministic, pure scoring API:
	- `compute_canon_confidence(replay_result, provenance, equivalence) -> CanonConfidenceScore`
- Implemented wiring helper:
	- `attach_canon_confidence(...) -> (ReplayEquivalenceReport, ProvenanceBundle)`
	- Populates both `ReplayEquivalenceReport.confidence` and `ProvenanceBundle.canon_confidence`
- Factor model implemented with explicit weights:
	- provenance completeness: 0.25
	- replay equivalence: 0.25
	- determinism guarantees: 0.20
	- identity continuity: 0.15
	- governance adherence: 0.15
- Degradation model implemented with structured reasons/impacts:
	- missing provenance segments
	- replay mismatch domains
	- determinism violation
	- simulation fallback usage
	- replay admissibility failures
- Replay contract update:
	- `chorais/runtime/replay_contract.py`
	- `ProvenanceBundle` now carries optional `canon_confidence: CanonConfidenceScore | None`
- Documentation updates:
	- New spec: `docs/specs/runtime/canon-confidence.md`
	- Updated: `docs/specs/runtime/replay-contract.md` (X.5.9.1 wiring and cross-link)
- New deterministic synthetic test suite:
	- `tests/runtime_validation/test_canon_confidence_x591.py`
	- Covers:
		- perfect provenance/equivalence high score
		- missing provenance chain degradation
		- governance mismatch degradation
		- identity mismatch degradation
		- determinism violation strong degradation
		- score wiring into equivalence/provenance

### 2026-04-11 16:45 - Validation Delta - X.5.9.1
- Static validation: no errors in new/updated runtime, docs, and tests.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py -q`
	- Result: 10 passed.

### 2026-04-11 16:45 - Reconciliation Note - X.5.9.1
- Baseline match/delta: Canon Confidence is now computed (not structural-only), deterministic, and wired to replay equivalence + provenance contracts.
- Intentional divergence: No policy gating thresholds (block/allow) implemented in this ticket, consistent with scope.
- Residual gap: Replay harness execution-path integration remains correctly deferred to X.5.9.3.
- Next action: proceed to X.5.9.2 (Runtime Provenance Chain).

---

## X.5.9.2 Intake and Reconciliation

### 2026-04-11 17:35 - Ticket Intake - X.5.9.2
- Status: Accepted with full GC implementation
- Request summary: Implement Runtime Provenance Chain with concrete chain element dataclasses, runtime capture wiring, deterministic serialization/hash stability, replay provenance comparison integration, canon-confidence consumption, tests, and docs.
- Dependencies confirmed: X.5.9.0 foundational contracts and canonical hashing complete; X.5.9.1 confidence scoring and wiring complete; X.5.8.8.x runtime governance enforcement baseline complete.

### 2026-04-11 17:35 - Implementation Delta - X.5.9.2
- Replay contract chain dataclasses tightened to concrete event contracts:
	- `GovernanceDecision(at, stage, decision, reason, diagnostics)`
	- `OperationalEvent(at, kind, details)`
	- `RestartEvent(at, reason, authorization_level_changed, details)`
	- `LoweringEvent(at, from_level, to_level, reason)`
	- `ProviderSelectionEvent(at, provider_id, model_family, model_name, tools_used, memory_used, reason)`
- Provenance serialization surface implemented in runtime contract:
	- `serialize_provenance_bundle(bundle) -> dict`
	- `deserialize_provenance_bundle(data) -> ProvenanceBundle`
	- deterministic helper validation and canonical hash compatibility retained.
- New runtime provenance capture/comparison module:
	- `chorais/runtime/provenance_chain.py`
	- `build_provenance_bundle_from_audit(...)`
	- `compare_provenance_bundles(original, replay, prior_report=...)`
	- Maps runtime audit events into identity/governance/operational/restart/lowering/provider chains.
- Runtime pipeline wiring in admissibility engine:
	- `RuntimeAdmissibilityEngine.last_provenance_bundle` added.
	- Provenance bundle now refreshed from `last_audit_record` after admissibility/restart/ownership/lowering updates.
- Test updates and additions:
	- Updated: `tests/runtime_validation/test_replay_contract_x590.py` for concrete chain fields + round-trip assertion.
	- Updated: `tests/runtime_validation/test_canon_confidence_x591.py` for concrete chain fields.
	- New: `tests/runtime_validation/test_provenance_chain_x592.py` validating:
		- chain population completeness
		- serialization/deserialization losslessness
		- deterministic hash stability across identical runs
		- provider-change divergence for hash + equivalence mismatch
		- confidence degradation from provenance inconsistency.
- Documentation updates:
	- Updated: `docs/specs/runtime/replay-contract.md` to X.5.9.2
	- New: `docs/specs/runtime/provenance-chain.md`
	- Added runtime capture and replay-comparison references.

### 2026-04-11 17:35 - Validation Delta - X.5.9.2
- Static validation:
	- no errors in updated runtime modules and test suites.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 16 passed.

### 2026-04-11 17:35 - Reconciliation Note - X.5.9.2
- Baseline match/delta: Runtime provenance is now modeled as a concrete deterministic bundle and wired from runtime audit surfaces; replay equivalence and confidence can consume provenance consistency directly.
- Intentional divergence: capture wiring is based on existing runtime audit vocabulary; deeper replay harness-native provenance generation remains in X.5.9.3+.
- Residual gap: full replay harness execution integration remains deferred by roadmap.
- Next action: run targeted validation and finalize X.5.9.2 acceptance.

---

## X.5.9.3 Intake and Reconciliation

### 2026-04-11 18:10 - Ticket Intake - X.5.9.3
- Status: Accepted with full GC implementation
- Request summary: Implement replay harness architecture and deterministic execution API (`replay_scena`) integrating runtime governance invocation, operational/provider simulation, provenance replay construction, provenance equivalence comparison, and canon-confidence attachment.
- Dependencies confirmed: X.5.9.0/1/2 complete; runtime governance baseline from X.5.8.8.x available.

### 2026-04-11 18:10 - Implementation Delta - X.5.9.3
- New replay harness runtime module:
	- `chorais/runtime/replay_harness.py`
- Top-level API implemented:
	- `replay_scena(context, original_provenance) -> (ReplayResult, ProvenanceBundle, ReplayEquivalenceReport)`
- Core harness components implemented:
	- `ReplayOrchestrator`
	- `OperationalSimulator`
	- `ProviderSimulator`
	- `GovernanceInvoker`
	- `ReplayArtifactRegistry` (deterministic in-memory hash lookup for EffectiveIR and RGE)
- Replay flow implementation:
	- resolves EffectiveIR/RGE by hashes in `ReplayContext`
	- reconstructs runtime context + identity from snapshots/chains
	- invokes `RuntimeAdmissibilityEngine`
	- executes deterministic operational/provider simulation without external calls
	- builds replay result + replay provenance
	- compares original vs replay provenance via `compare_provenance_bundles`
	- computes and attaches canon confidence via `attach_canon_confidence`
- Runtime exports updated:
	- `chorais/runtime/__init__.py` now exports replay harness API/components.
- Hash stability adjustment:
	- `hash_provenance_bundle(...)` now excludes derived `canon_confidence` from hash identity surface to preserve structural provenance hash parity across confidence attachment.
- New deterministic harness test suite:
	- `tests/runtime_validation/test_replay_harness_x593.py`
	- Covers:
		- identical plan replay equivalence true + provenance hash parity + high confidence
		- operational simulation drift causes operational mismatch and degraded confidence
		- provider simulation drift causes provider mismatch, failed outcome, and degraded confidence
- Documentation extended:
	- `docs/specs/runtime/replay-contract.md` updated to X.5.9.3 with harness architecture, component responsibilities, replay flow, determinism guarantees.

### 2026-04-11 18:10 - Validation Delta - X.5.9.3
- Static validation:
	- no errors in replay harness runtime module, exports, docs, and tests.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 19 passed.

### 2026-04-11 18:10 - Reconciliation Note - X.5.9.3
- Baseline match/delta: Replay harness is now implemented as executable runtime contract infrastructure with deterministic governance invocation, simulation, provenance/equivalence generation, and confidence wiring.
- Intentional divergence: artifact resolution is currently in-memory registry-backed for deterministic test/runtime API integration; external governance tooling invocation wiring remains for downstream tickets.
- Residual gap: replay-driven golden matrix and concurrency determinism expansion remain in X.5.9.9 and X.5.9.10.
- Next action: proceed to X.5.9.4 (Deterministic Operational Simulation deepening).

---

## X.5.9.4 Intake and Reconciliation

### 2026-04-11 18:40 - Ticket Intake - X.5.9.4
- Status: Accepted with full GC implementation
- Request summary: Implement deterministic operational simulation semantics from `ReplaySimulationPlan` and wire them into replay harness and provenance operational chain.
- Dependencies confirmed: X.5.9.0, X.5.9.2, and X.5.9.3 completed and validated.

### 2026-04-11 18:40 - Implementation Delta - X.5.9.4
- New deterministic operational simulation module:
	- `chorais/runtime/operational_simulation.py`
- `OperationalSimulator` API implemented with plan-driven semantics:
	- `next_retry_delay_ms()`
	- `next_backoff_delay_ms()`
	- `current_stasis_window()`
	- `record_operational_event(kind, details)`
	- deterministic event-chain retrieval via `operational_chain()`
- Simulator semantics implemented:
	- retry delays are emitted deterministically from `RetrySchedule` bounds
	- backoff delays are emitted deterministically from `BackoffSchedule`
	- stasis windows are resolved logically with deterministic advancement on `stasis_exit`
	- operational events are appended deterministically with canonical timestamps
- Replay harness wiring updates:
	- `chorais/runtime/replay_harness.py` now consumes `OperationalSimulator(plan=context.simulation_plan)`
	- retry/backoff/stasis behavior is sourced exclusively from simulator methods
	- operational escalation events (`provider_outage`, `operational_failure_escalated`) emitted through simulator event recorder
	- replay provenance operational chain now sourced from simulator-owned deterministic event chain
- Runtime export update:
	- `chorais/runtime/__init__.py` now exports `OperationalSimulator` from dedicated simulation module.
- New deterministic tests:
	- `tests/runtime_validation/test_operational_simulation_x594.py`
	- Covers fixed retry sequences, exponential backoff behavior, multiple stasis windows, deterministic event-chain emission, and replayed identical-plan equality.
- Documentation update:
	- `docs/specs/runtime/replay-contract.md` updated to X.5.9.4 with operational simulation semantics and Mermaid architecture flow.

### 2026-04-11 18:40 - Validation Delta - X.5.9.4
- Static validation:
	- no errors in updated runtime modules, tests, and docs.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_operational_simulation_x594.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 22 passed.

### 2026-04-11 18:40 - Reconciliation Note - X.5.9.4
- Baseline match/delta: Deterministic operational simulation is now fully plan-driven and integrated into replay and provenance without wall-clock or external dependencies.
- Intentional divergence: governance decision semantics remain outside X.5.9.4 scope and continue to be handled by replay harness governance invocation layer.
- Residual gap: provider simulation depth and fidelity improvements continue in X.5.9.5.
- Next action: proceed to X.5.9.5 (Deterministic Provider Simulation deepening).

---

## X.5.9.5 Intake and Reconciliation

### 2026-04-11 19:05 - Ticket Intake - X.5.9.5
- Status: Accepted with full GC implementation
- Request summary: Implement deterministic provider simulation semantics, strict attempt mapping behavior, replay harness integration, provider provenance capture, and deterministic validation coverage.
- Dependencies confirmed: X.5.9.0, X.5.9.2, X.5.9.3 complete.

### 2026-04-11 19:05 - Implementation Delta - X.5.9.5
- New deterministic provider simulation module:
	- `chorais/runtime/provider_simulation.py`
- `ProviderSimulator` implemented with strict semantics:
	- `next_outcome(attempt)` resolves by exact `at_attempt` mapping
	- duplicate attempt mappings rejected (`ProviderSimulationPolicyError`)
	- missing attempt mapping raises deterministic strict error (`ProviderSimulationMissingAttemptError`)
- Replay harness integration updates:
	- `chorais/runtime/replay_harness.py` now consumes `ProviderSimulator(context.simulation_plan.provider_simulation)`
	- provider outcomes drive replay behavior deterministically:
		- success -> proceed
		- transient_failure / rate_limit -> provider outage + retry/backoff/stasis operational events via `OperationalSimulator`
		- permanent_failure -> deterministic escalation and failed outcome
		- missing attempt mapping -> deterministic escalation and failed outcome
	- each simulated provider call emits `ProviderSelectionEvent` with reason:
		- `replay_simulated_outcome:<outcome>`
	- provider event defaults sourced from replay context provenance or runtime admissibility selection record.
- Runtime exports updated:
	- `chorais/runtime/__init__.py` now exports `ProviderSimulator` from provider simulation module.
- New deterministic provider simulation tests:
	- `tests/runtime_validation/test_provider_simulation_x595.py`
	- Covers:
		- all-success outcomes
		- transient failure followed by success
		- permanent failure
		- rate limit patterns
		- missing-attempt strict policy behavior
		- conflicting attempt explicit error behavior
		- replay determinism across repeated runs with identical plans.
- Replay harness baseline test alignment:
	- updated provider reason expectation in `tests/runtime_validation/test_replay_harness_x593.py` to match replay_simulated_outcome semantics.

### 2026-04-11 19:05 - Validation Delta - X.5.9.5
- Static validation:
	- no errors in updated runtime modules, tests, and docs.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_provider_simulation_x595.py tests/runtime_validation/test_operational_simulation_x594.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 27 passed.

### 2026-04-11 19:05 - Reconciliation Note - X.5.9.5
- Baseline match/delta: Provider behavior in replay is now fully deterministic, plan-driven, strict-mapped, and captured in provenance without external provider dependencies.
- Intentional divergence: strict missing-attempt policy raises deterministic simulation error path instead of implicit fallback/default outcome.
- Residual gap: identity-aware replay semantics and restart/lowering replay semantics continue in X.5.9.6 and X.5.9.7.
- Next action: proceed to X.5.9.6 (Identity-Aware Replay Semantics).

---

## X.5.9.6 Intake and Reconciliation

### 2026-04-11 19:40 - Ticket Intake - X.5.9.6
- Status: Accepted with full GC implementation
- Request summary: Implement identity-aware replay semantics with deterministic identity reconstruction, immutable initiator enforcement, ordered ownership/execution transition replay, identity drift reproduction, identity equivalence mismatches, and confidence degradation integration.
- Dependencies confirmed: X.5.9.0/1/2/3 complete and validated.

### 2026-04-11 19:40 - Implementation Delta - X.5.9.6
- Replay harness identity reconstruction/enforcement implementation:
	- `chorais/runtime/replay_harness.py`
	- Added `IdentityState` and `_reconstruct_identity(...)`
	- Reconstructs runtime identity from `ReplayContext.identity_chain`
	- Enforces immutable initiator identity against original provenance (`replay.provenance_mismatch.initiator_identity` diagnostic)
	- Replays ordered ownership and execution identity events into replay provenance `IdentityChain`
	- Derives deterministic identity drift flags from identity-transition reasons
- Identity-driven replay governance integration:
	- permission drift scenarios invoke `restart_from_stasis(...)`
	- lowered + permission drift scenarios invoke `evaluate_scena_lowering(...)`
	- identity and drift diagnostics flow into replay governance decision chain generation
	- governance decision synthesis now includes conditional `restart_decision`, `drift_decision`, and `lowering_decision` semantics when triggered.
- Provenance equivalence expansion for identity chain:
	- `chorais/runtime/provenance_chain.py`
	- Added detailed identity mismatch detection:
		- initiator mismatch
		- ownership event count/order/value/reason mismatch
		- execution identity event count/order/value/scope/reason mismatch
	- All surfaced as `ReplayMismatch(domain=IDENTITY_CHAIN)`.
- Canon confidence identity integration tightening:
	- `chorais/runtime/canon_confidence.py`
	- Added degradation for missing ownership/execution identity events.
	- Added governance-adherence failure trigger for initiator provenance mismatch diagnostic.
- New identity replay test suite:
	- `tests/runtime_validation/test_identity_replay_x596.py`
	- Positive tests:
		- multiple ownership + execution transitions replayed with equivalence true and high confidence.
	- Negative tests:
		- ownership mutation mismatch
		- execution identity mutation mismatch
		- missing identity event mismatch
		- extra identity event mismatch
		- scope mismatch
	- Drift tests:
		- owner inactive / execution identity invalid markers
		- permission drift restart behavior and lowering decision reproduction.

### 2026-04-11 19:40 - Validation Delta - X.5.9.6
- Static validation:
	- no errors in replay harness, provenance comparator, confidence model, new tests, and docs.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_identity_replay_x596.py tests/runtime_validation/test_provider_simulation_x595.py tests/runtime_validation/test_operational_simulation_x594.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 30 passed.

### 2026-04-11 19:40 - Reconciliation Note - X.5.9.6
- Baseline match/delta: Replay now treats identity as a first-class deterministic contract surface with immutable initiator validation, ordered transition replay, drift-aware enforcement behavior, and detailed identity equivalence mismatch reporting.
- Intentional divergence: identity drift flags are derived deterministically from replay identity event reasons (`owner_inactive`, `execution_invalid`/`identity_invalid`) to keep replay pure and reproducible.
- Residual gap: restart/lowering replay semantics deepening and broader scenario coverage continue in X.5.9.7.
- Next action: proceed to X.5.9.7 (Restart & Scena-Lowering Replay Semantics).

---

## X.5.9.7 Intake and Reconciliation

### 2026-04-12 09:15 - Ticket Intake - X.5.9.7
- Status: Accepted with full GC implementation
- Request summary: Implement deterministic replay lifecycle semantics for restart, scena lowering, and permission drift, and integrate lifecycle chains into provenance, equivalence, and confidence outcomes.
- Dependencies confirmed: X.5.9.0, X.5.9.2, X.5.9.3, X.5.9.4, and X.5.9.6 complete.

### 2026-04-12 09:15 - Implementation Delta - X.5.9.7
- Replay harness lifecycle implementation expanded:
	- `chorais/runtime/replay_harness.py`
	- Added explicit lifecycle phases:
		- initial admissibility
		- restart handling loop (`scena_snapshot.restart_count`)
		- lowering handling (`scena_snapshot.lowered`)
		- post-lifecycle provider/operational simulation
- Restart replay semantics implemented:
	- each restart re-invokes `restart_from_stasis(...)`
	- permission drift preconditions applied deterministically
	- replay emits deterministic `RestartEvent` entries
	- `authorization_level_changed` derived from restart diagnostics
- Lowering replay semantics implemented:
	- lowering invokes `evaluate_scena_lowering(...)`
	- lowered envelope application deterministic (`hard` for permission-drift lifecycle)
	- replay emits deterministic `LoweringEvent` entries
- Provenance replay population now explicitly writes lifecycle chains:
	- replay `ProvenanceBundle.restart_chain`
	- replay `ProvenanceBundle.lowering_chain`
- Lifecycle equivalence checks implemented:
	- `chorais/runtime/provenance_chain.py`
	- Added `_restart_chain_mismatches(...)` and `_lowering_chain_mismatches(...)`
	- Mismatch domain mapping:
		- ordering/payload mismatch -> `OPERATIONAL_SEQUENCE`
		- decision mismatch (`authorization_level_changed`, lowering levels) -> `GOVERNANCE_DECISION`
- New lifecycle replay test suite:
	- `tests/runtime_validation/test_restart_lowering_replay_x597.py`
	- Positive coverage:
		- one restart, no lowering
		- multiple restarts
		- lowering with permission drift
		- restart + lowering combination
	- Negative coverage:
		- modified restart authorization flag
		- missing lowering event
		- extra lowering event
		- changed lowering levels
	- Assertions include equivalence, mismatch domains, and confidence degradation.

### 2026-04-12 09:15 - Validation Delta - X.5.9.7
- Static validation:
	- no errors in replay harness, provenance comparator, lifecycle tests, and docs.
- Targeted test execution:
	- Command: `python -m pytest tests/runtime_validation/test_restart_lowering_replay_x597.py tests/runtime_validation/test_identity_replay_x596.py tests/runtime_validation/test_provider_simulation_x595.py tests/runtime_validation/test_operational_simulation_x594.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 36 passed.

### 2026-04-12 09:15 - Reconciliation Note - X.5.9.7
- Baseline match/delta: Replay lifecycle semantics for restart, lowering, and permission drift are now deterministic, provenance-backed, and equivalence-visible.
- Intentional divergence: lifecycle event timestamps are deterministic logical replay timestamps, not wall-clock reproductions, to preserve replay purity.
- Residual gap: next tranche item is provenance serialization hardening and broader replay golden integration in X.5.9.8+.
- Next action: proceed to X.5.9.8 (Provenance Bundle Serialization hardening).

---

## X.5.9.8 Intake and Reconciliation

### 2026-04-12 10:05 - Ticket Intake - X.5.9.8
- Status: Accepted with full GC implementation
- Request summary: Harden provenance/replay canonical serialization and hashing with deterministic normalization rules, add serialization APIs for replay structures, and integrate provenance hash metadata into replay equivalence and audit surfaces.
- Dependencies confirmed: X.5.9.2 and X.5.9.7 complete.

### 2026-04-12 10:05 - Implementation Delta - X.5.9.8
- Canonical serialization and hashing expansion:
	- `chorais/runtime/replay_contract.py`
	- added serializer APIs:
		- `serialize_replay_result(...)`
		- `serialize_replay_context(...)`
		- `serialize_simulation_plan(...)`
	- added replay hashing helpers:
		- `hash_replay_result(...)`
		- `hash_replay_context(...)`
	- `ReplayEquivalenceReport` extended with:
		- `original_provenance_hash`
		- `replay_provenance_hash`
		- `provenance_hash_equal`
	- canonical normalization hardened for deterministic key ordering, enum/string normalization, UUID normalization, explicit null stability, and fixed float precision.
	- canonical timestamp normalization preserved at stable UTC second precision (`YYYY-MM-DDTHH:MM:SSZ`) to avoid replay lifecycle false mismatches.
- Provenance equivalence hash integration:
	- `chorais/runtime/provenance_chain.py`
	- computes canonical hash for original/replay provenance bundles
	- surfaces hash mismatch as deterministic `ReplayMismatch(domain=AUDIT)` evidence
	- populates new report hash metadata fields.
- Runtime audit hash propagation:
	- `chorais/runtime/admissibility.py`
	- `RuntimeAuditRecord` now carries `provenance_hash`
	- provenance refresh path computes/stores canonical provenance hash with each refreshed bundle.
- Test coverage additions:
	- `tests/runtime_validation/test_replay_contract_x590.py`
		- added replay-context and simulation-plan serialization assertions
		- added replay-context hash determinism assertion
		- added canonical timestamp second-precision stability assertion
	- `tests/runtime_validation/test_replay_harness_x593.py`
		- added assertions for report provenance hash fields and equality flags.

### 2026-04-12 10:05 - Validation Delta - X.5.9.8
- Targeted regression execution:
	- Command: `python -m pytest tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_provenance_chain_x592.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_operational_simulation_x594.py tests/runtime_validation/test_provider_simulation_x595.py tests/runtime_validation/test_identity_replay_x596.py tests/runtime_validation/test_restart_lowering_replay_x597.py -q`
	- Result: 36 passed.
- Follow-up focused verification after new assertions:
	- Command: `python -m pytest tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_provenance_chain_x592.py -q`
	- Result: 14 passed.

### 2026-04-12 10:05 - Reconciliation Note - X.5.9.8
- Baseline match/delta: Canonical serialization/hashing now spans provenance, replay context/result, simulation plans, and equivalence/audit reporting surfaces with deterministic hash metadata.
- Intentional divergence: timestamp canonicalization remains second-precision UTC to preserve established replay lifecycle equivalence expectations while retaining canonical stability.
- Residual gap: replay-driven golden bundles and concurrency determinism stress surfaces proceed in X.5.9.9 and X.5.9.10.
- Next action: proceed to X.5.9.9 (Replay-Driven Golden Tests).

---

## X.5.9.9 Intake and Reconciliation

### 2026-04-12 10:40 - Ticket Intake - X.5.9.9
- Status: Accepted with full GC implementation
- Request summary: Build execution-driven replay golden enforcement suite covering positive and negative replay semantics, canonical fixture locking, provenance hash stability, replay equivalence reproducibility, and concurrency determinism.
- Dependencies confirmed: X.5.9.0 through X.5.9.8 complete.

### 2026-04-12 10:40 - Implementation Delta - X.5.9.9
- New replay-golden module created:
	- `tests/replay_golden/`
	- `__init__.py`
	- `utils.py`
		- canonical/stable JSON helpers
		- replay-result volatile-field normalization for runtime timestamps/provenance hash surfaces
		- fixture read/write and canonical fixture hash helpers
	- `scenarios.py`
		- deterministic positive scenarios:
			- baseline equivalence
			- identity transitions
			- operational retry/backoff/stasis
			- provider rate-limit then permanent failure
			- restart/lowering with permission drift
		- deterministic negative mismatch scenarios:
			- identity event mutation
			- provider outcome mutation
			- operational sequence mutation
			- restart/lowering mutation
			- governance decision mutation
	- `build_goldens.py`
		- manual fixture generation utility for canonical replay artifacts
	- `test_replay_goldens_x599.py`
		- positive golden assertions
		- negative golden assertions
		- provenance hash stability checks
		- replay double-run equivalence checks
		- concurrency determinism replay checks (parallel workers)
- Golden fixtures committed:
	- `tests/replay_golden/fixtures/<case>/`
	- per-case artifacts:
		- `provenance_bundle.json`
		- `replay_result.json`
		- `replay_equivalence.json`
		- `canon_confidence.json`
		- `provenance_hash.json`
- Documentation added:
	- `docs/specs/runtime/replay-goldens.md`
	- covers philosophy, fixture format, manual regeneration, determinism validation, and mismatch interpretation.

### 2026-04-12 10:40 - Validation Delta - X.5.9.9
- Golden fixture generation:
	- Command: `python -m tests.replay_golden.build_goldens`
	- Result: fixtures materialized for 10 scenarios (5 positive, 5 negative).
- X.5.9.9 suite validation:
	- Command: `python -m pytest tests/replay_golden/test_replay_goldens_x599.py -q`
	- Result: 5 passed, 25 subtests passed.

### 2026-04-12 10:40 - Reconciliation Note - X.5.9.9
- Baseline match/delta: Replay system now has canonical, execution-driven golden enforcement for provenance, replay result/equivalence surfaces, confidence scoring, mismatch determinism, and concurrent replay reproducibility.
- Intentional divergence: replay-result golden comparisons normalize runtime volatile timestamp/provenance-hash fields produced by live audit sampling so the suite locks structural replay determinism and semantic equivalence surfaces.
- Residual gap: cross-version execution matrix is CI-governed (run same golden suite across supported Python versions).
- Next action: proceed to X.5.9.10 (Concurrency Determinism Tests).

---

## X.5.9.10 - Concurrency Determinism Tests

### Intake - 2026-04-12 11:00 - X.5.9.10
- **Ticket Summary**: Validate that all runtime governance, provenance capture, and replay behaviour is deterministic under concurrency.
- **Ticket Scope**: Six independent concurrency dimensions (execution interleaving, provenance capture, identity, governance, restart/lowering, replay) plus stress tests (200 concurrent workers, 10 repetitions).
- **Test Harness Design**: ThreadPoolExecutor-based concurrent task runner with custom hash-function support, determinism assertion framework.
- **Dependencies**: X.5.9.0-X.5.9.9 infrastructure (replay harness, canonical contracts, golden scenarios).
- **Acceptance**: Full concurrency test harness, all 6 dimensions tested, stress tests, no nondeterminism detected, full docs.

### 2026-04-12 11:15 - Implementation - X.5.9.10

#### Code Phase
- Created `/tests/concurrency/` directory structure
- Created `harness.py` with concurrency utilities:
	- `ConcurrencyRunResult`, `ConcurrencyEqualityReport` dataclasses
	- `run_concurrent(task, concurrency=50)` - generic concurrent runner
	- `run_concurrent_with_hash_fn(task, hash_fn, concurrency=50)` - runner with custom hash
	- `assert_concurrent_determinism(results)` - equality assertion + reporting
	- `assert_concurrent_determinism_per_case(results, case_key="case_index")` - per-case determinism assertion
	- `assert_concurrent_provenance_equivalence(results)` - provenance-specific assertion
	- `deterministic_scena_builder()`, `deterministic_replay_runner()` utilities

- Created 7 test modules covering 6 concurrency dimensions:
	- `test_concurrent_execution_x5910.py`: 4 test methods
		- provenance determinism under concurrent execution
		- identity chain isolation under concurrency
		- governance decision determinism
		- operational event ordering determinism
	- `test_concurrent_provenance_x5910.py`: 5 test methods
		- provenance hashing determinism
		- event count stability
		- timestamp stable ordering
		- provider event ordering determinism
	- `test_concurrent_identity_x5910.py`: 5 test methods
		- identity chain stability
		- no identity leakage across concurrent scena
		- identity ordering determinism
		- permission drift determinism
	- `test_concurrent_governance_x5910.py`: 5 test methods
		- governance decision determinism
		- decision ordering determinism
		- governance diagnostics determinism
		- admissibility outcome determinism
	- `test_concurrent_restart_lowering_x5910.py`: 5 test methods
		- restart event determinism
		- lowering event determinism
		- restart event ordering determinism
		- restart authorization change determinism
		- lowering level transition determinism
	- `test_concurrent_replay_x5910.py`: 6 test methods
		- replay provenance determinism
		- replay result determinism
		- replay equivalence report determinism
		- replay confidence score determinism
		- replay mismatch report determinism
	- `test_concurrency_stress_x5910.py`: 4 stress test methods
		- 200 concurrent scena execution × 10 repetitions
		- 200 concurrent replays × 10 repetitions
		- mixed concurrent execution+replay
		- provenance corruption detection under load

- Documentation:
	- `docs/specs/runtime/concurrency-determinism.md`: complete concurrency semantics documentation

#### Test Design Fix
- Initial test run detected test design issue: tests cycled through 5 different positive cases concurrently but asserted all runs should be identical.
- **Root cause**: Different cases have different expected behavior (e.g., identity_transitions case has 2 events vs baseline_equivalence with 1 event).
- **Fix**: Modified `run_case()` to deep copy inputs (prevents concurrent mutation of shared test data).
- **Fix**: Added `assert_concurrent_determinism_per_case()` helper to group results by case and verify determinism within each case group.
- **Fix**: Updated all 30 test methods to include case_index in returned data and use per-case determinism assertion.
- **Fix**: Normalized hash functions to exclude case_index from hashing.
- **Result**: All 30 concurrency tests now pass (previously detected test design issues, not runtime issues).

### 2026-04-12 11:30 - Validation Delta - X.5.9.10
- All test markers configured:
	- All test classes decorated with `@pytest.mark.slow`
	- Can exclude slow tests with `pytest -m "not slow"`
- Test execution:
	- Command: `python -m pytest tests/concurrency/ -v`
	- Result: 30 tests passed, 20 subtests passed (stress test repetition breakdowns)
	- Execution time: ~10 seconds (under slow threshold)
- Regression validation:
	- Replay golden tests still pass: 5 tests, 25 subtests
	- No breakage from deep copy addition to run_case()

### 2026-04-12 11:35 - Reconciliation Note - X.5.9.10
- Baseline match/delta: Concurrency test suite validates deterministic replay under all 6 semantic dimensions (execution, provenance, identity, governance, restart/lowering, replay) with stress tests at 200 concurrent workers. Test design fixed during initial implementation to properly group by case and validate per-case determinism rather than cross-case identity.
- Intentional divergence: test cases have different expected behavior (e.g., case with identity transition has 2 events vs baseline with 1), so determinism is validated within each case group, not across all cases.
- Residual gap: replay-driven concurrency matrix for >6 concurrent dimensions is future expansion; current suite covers semantic determinism for core governance surfaces.
- Next action: proceed to X.5.9.11 (Documentation & Governance Integration - final tranche ticket).

---

### 2026-04-12 12:00 - Implementation - X.5.9.11 (Documentation & Governance Integration)

#### Documentation Artifact Creation

**New Guides Created (3 comprehensive documents):**

1. **`/docs/guides/replay-developer-guide.md`** (520+ lines, 8 sections)
	- Quick start with minimal replay example
	- Running replay scenarios programmatically
	- Interpreting ReplayEquivalenceReport
	- Using ProvenanceBundle for analysis
	- Writing replay-driven tests (test fixtures, assertions, patterns)
	- Debugging replay mismatches (step-by-step guide)
	- Simulation generation and customization
	- Command reference for replay APIs

2. **`/docs/guides/test-infrastructure-guide.md`** (550+ lines, 8 sections)
	- Overview of replay-driven test structure
	- Golden test framework (fixtures, baseline data, execution)
	- Concurrency test harness API and usage
	- Test markers and pytest configuration (@pytest.mark.slow)
	- Running test suites locally and in CI
	- Adding new replay-driven tests
	- Debugging test failures and analyzing output
	- CI/CD integration and regression gates

3. **`/docs/guides/audit-integration.md`** (370+ lines, 7 sections)
	- Provenance in audit records (structure, capture, storage)
	- Replay verification workflow (detecting governance divergence)
	- Confidence scores in governance (approvals, escalations, thresholds)
	- Incident response with replay (forensics, root-cause analysis)
	- Provenance forensics patterns (provider failures, identity drift, governance violations)
	- Audit reporting with confidence breakdown
	- Long-term provenance archival (retention, compliance)

4. **`/docs/guides/governance-integration.md`** (320+ lines, 5 sections)
	- Governance metadata integration (EffectiveIR with replay semantics, RGE with replay constraints)
	- Runtime governance integration (identity replay in admissibility, provider simulation, operational simulation)
	- Policy lifecycle integration (policy change detection, replay compatibility validation, deployment criteria)
	- Replay in policy validation (pre-execution checks, regression testing)
	- Cross-references to X.5.7, X.5.8, and X.5.9 specs

**Core Specification Enhancements (3 specifications):**

1. **`/docs/specs/runtime/replay-contract.md`** - Enhanced
	- Added detailed serialization examples (canonical JSON format rules)
	- Added serialized payload examples (ReplayContext, ProvenanceBundle, ReplayEquivalenceReport)
	- Added integration with other subsystems (X.5.7 governance, X.5.8 runtime governance, X.5.9 tests, audit)
	- Added Python implementation patterns (core dataclasses, canonical hashing, replay invocation)
	- Added version history (X.5.9.0-X.5.9.11)

2. **`/docs/specs/runtime/provenance-chain.md`** - Enhanced
	- Added detailed chain semantics with JSON examples:
		- Governance decision chain structure and example
		- Provider selection chain structure and example
		- Operational event chain structure and details by kind
		- Identity chain structure (ownership and execution events)
	- Added forensics patterns (finding provider failures, analyzing retry behavior, auditing governance decisions, detecting identity drift, analyzing replay divergence)
	- Added audit storage integration (AuditRecord with provenance, integrity verification)
	- Added version history (X.5.9.2-X.5.9.11)

3. **`/docs/specs/runtime/canon-confidence.md`** - Enhanced
	- Added detailed scoring algorithm:
		- Provenance Completeness factor calculation (0.25 weight)
		- Replay Equivalence factor calculation (0.25 weight)
		- Determinism Guarantees factor calculation (0.20 weight)
		- Identity Continuity factor calculation (0.15 weight)
		- Governance Adherence factor calculation (0.15 weight)
	- Added degradation model with specific examples (missing segments, mismatches, hash divergence)
	- Added final score computation pipeline (factors + degradations, clamping)
	- Added integration examples (governance decision integration, incident response priority, audit reporting)
	- Added version history (X.5.9.1-X.5.9.11)

#### Documentation Validation
- All guide files created without errors (1,760+ lines total)
- All spec enhancements applied successfully with preserved existing content
- Cross-references validated:
	- Governance Integration Guide → Governance Model Spec ✓
	- Governance Integration Guide → Runtime Governance Spec ✓
	- Governance Integration Guide → Replay Developer Guide ✓
	- All guides → Relevant specs ✓

#### Acceptance Criteria Verification
✓ Requirement: 7 required documentation artifacts
- 4 new guides created (replay-developer, test-infrastructure, audit-integration, governance-integration)
- 3 core specs enhanced (replay-contract, provenance-chain, canon-confidence)

✓ Requirement: Governance metadata integration
- Governance Integration guide covers EffectiveIR and RGE extensions with replay semantics
- Policy lifecycle integration and replay compatibility validation documented

✓ Requirement: Audit integration
- Audit Integration guide documents provenance in audit records, forensics patterns, compliance reporting
- Provenance Chain spec includes audit storage integration

✓ Requirement: Developer documentation
- Replay Developer Guide (API usage, debugging, testing patterns)
- Test Infrastructure Guide (test framework, harness API, CI integration)
- Detailed code examples throughout all guides

✓ Requirement: Governance discoverable
- All governance integration patterns explicit in Governance Integration guide
- Confidence scoring in governance decisions documented

✓ Requirement: Auditability enhanced
- Forensics patterns, incident response, compliance reporting documented
- Provenance integrity verification documented

✓ Requirement: Full cross-references
- Bidirectional links between X.5.7, X.5.8, X.5.9 documentation
- Integration guide serves as unified reference point

### 2026-04-12 12:15 - Reconciliation Note - X.5.9.11

- Baseline match/delta: X.5.9.11 delivers complete documentation and governance integration for deterministic replay system with all 7 required artifacts created/enhanced (4 guides + 3 specs), governance metadata integration patterns, audit integration with forensics patterns, developer-facing API documentation, and comprehensive cross-references.
- Coverage verified: All acceptance criteria met - governance integration, audit integration, developer docs, cross-references, governance discoverability, and auditability enhancements.
- Documentation completeness: 1,760+ lines of new/enhanced documentation across 7 artifacts, covering developer API, test infrastructure, audit integration, governance integration, and specification enhancements.
- Tranche closure status: X.5.9.0 through X.5.9.11 fully implemented, validated, and documented. Deterministic replay system is complete end-to-end with governance integration, audit integration, and comprehensive developer/operator documentation.

---

### 2026-04-12 13:10 - Intake - X.5.9.12 (DECOR Gap Closure)

Ticket objective: close five DECOR reconciliation gaps without changing baseline replay semantics.

Targeted gaps:
1. cross-version replay compatibility contract
2. confidence model versioning + regression policy
3. concurrency nondeterminism -> governance escalation integration
4. provider simulation fidelity criteria + calibration loop
5. provenance lifecycle/storage strategy

Implementation intent: governance-level hardening, metadata contracts, lifecycle utilities, and validation tests.

### 2026-04-12 13:25 - Implementation - X.5.9.12

#### Runtime Contract and Governance Wiring

Updated `chorais/runtime/replay_contract.py`:
- Added schema metadata fields:
	- `ReplayContext.schema_version`
	- `ReplayResult.schema_version`
	- `ProvenanceBundle.schema_version`
- Added constants:
	- `REPLAY_SCHEMA_VERSION = "1.0.0"`
	- `CONFIDENCE_MODEL_VERSION = "1.0.0"`
- Added compatibility API:
	- `is_replay_schema_compatible(source_schema_version, target_schema_version)`
	- semver parsing helper `_parse_semver(...)`
- Added mismatch domain:
	- `ReplayMismatchDomain.CONCURRENCY_DRIFT`
- Extended confidence payload:
	- `CanonConfidenceScore.confidence_model_version`
- Added schema-version deserialization defaulting for provenance payloads.

Updated `chorais/runtime/replay_harness.py`:
- Added schema negotiation guard in replay orchestration:
	- rejects incompatible schema versions before simulation execution
	- emits deterministic diagnostic: `replay.admissibility.schema_version_incompatible`
	- encodes failure semantics via `ReplayFailure(type=REPLAY_ADMISSIBILITY_FAILURE)`
	- returns deterministic non-equivalent report with failed outcome
	- confidence scoring is still attached and degraded
- Added governance mapping helper:
	- `governance_outcome_from_replay(report, approval_threshold=0.85)`
	- enforces `reject_or_escalate` when non-equivalent + concurrency drift or low confidence

Updated `chorais/runtime/canon_confidence.py`:
- Added model version + policy constants:
	- `CONFIDENCE_DELTA_REVIEW_THRESHOLD = 0.05`
	- `CONFIDENCE_DELTA_REJECT_THRESHOLD = 0.10`
- Added helpers:
	- `confidence_delta(previous, current)`
	- `confidence_delta_policy_outcome(previous, current)`
- Extended scoring:
	- accepts `confidence_model_version` input
	- wires version to `CanonConfidenceScore`
	- treats `CONCURRENCY_DRIFT` as high-severity mismatch
	- explicit `concurrency_drift_detected` degradation
	- governance degradation now includes `replay.admissibility.*` diagnostics

#### New Lifecycle/Fidelity Utilities

Created `chorais/runtime/provider_fidelity.py`:
- `normalized_distribution(...)`
- `distribution_total_variation_distance(...)`
- `evaluate_provider_fidelity(...)`
- `ProviderFidelityReport`

Created `chorais/runtime/provenance_lifecycle.py`:
- `compact_provenance_bundle(...)`
- `compress_provenance_bundle(...)`
- `decompress_provenance_bundle(...)`
- deterministic chain compaction strategy (head + tail window)
- compression algorithm constant: `COMPRESSION_ALGORITHM = "zlib"`

#### Documentation Updates (X.5.9.12 sections)

Updated:
- `docs/specs/runtime/replay-contract.md`
	- cross-version compatibility contract
	- schema fields + matrix + version negotiation + boundary tests
- `docs/specs/runtime/canon-confidence.md`
	- confidence model versioning + delta policy + migration test requirements
- `docs/guides/governance-integration.md`
	- concurrency drift determinism gate + threshold-coupled escalation logic
- `docs/guides/test-infrastructure-guide.md`
	- provider fidelity criteria + calibration loop + TVD regression policy
- `docs/guides/audit-integration.md`
	- provenance lifecycle: budget, compaction, compression, indexing, lifecycle tests

#### Tests Added (X.5.9.12)

1. `tests/runtime_validation/test_concurrency_governance_integration_x5912.py`
	- injected concurrency drift mismatch
	- asserts: non-equivalence, confidence below threshold, governance escalation

2. `tests/runtime_validation/test_provider_fidelity_x5912.py`
	- fidelity within threshold (pass)
	- fidelity drift exceeds threshold (fail path)

3. `tests/runtime_validation/test_provenance_lifecycle_x5912.py`
	- compaction + compression + decompression + replay equivalence validation
	- chain-depth compaction deterministic behavior

Extended existing suites:
- `tests/runtime_validation/test_replay_contract_x590.py`
	- schema serialization + compatibility matrix checks
- `tests/runtime_validation/test_replay_harness_x593.py`
	- compatible version replay success
	- incompatible version deterministic replay failure
- `tests/runtime_validation/test_canon_confidence_x591.py`
	- model version wiring
	- delta-policy review and reject path checks

### 2026-04-12 13:30 - Validation Delta - X.5.9.12

Targeted validation command:
- `/home/calum/dev/chorus/.venv/bin/python -m pytest -q tests/runtime_validation/test_replay_contract_x590.py tests/runtime_validation/test_replay_harness_x593.py tests/runtime_validation/test_canon_confidence_x591.py tests/runtime_validation/test_concurrency_governance_integration_x5912.py tests/runtime_validation/test_provider_fidelity_x5912.py tests/runtime_validation/test_provenance_lifecycle_x5912.py`

Result:
- **27 passed**
- execution time: ~0.36s
- no diagnostics/lint/type errors on touched files

### 2026-04-12 13:35 - Reconciliation Note - X.5.9.12

- Gap #1 closed: replay schema compatibility contract and deterministic rejection path implemented and tested.
- Gap #2 closed: confidence model version metadata and delta-governance policy implemented and tested.
- Gap #3 closed: concurrency nondeterminism now explicitly maps to governance escalation via replay outcome helper and negative test.
- Gap #4 closed: provider simulation fidelity criteria and calibration metric (TVD) implemented with regression tests.
- Gap #5 closed: provenance lifecycle strategy implemented (compaction, compression, indexing guidance) with lifecycle replay validation tests.

Closure status:
- X.5.9.12 implemented, documented, and validated.
- Deterministic replay envelope is now version-safe, confidence-stable, concurrency-aware, simulation-credible, and lifecycle-sustainable.

---

## X.5.9.13 — Confidence Model Versioning (Reconcile + Harden)

### 2026-04-12 14:00 - Intake - X.5.9.13
- **Status:** Reconciled — implementation complete in X.5.9.12 without further code delta.
- **Reconciliation basis:** X.5.9.12 delivered all substantive confidence-model versioning work:
  - `CONFIDENCE_MODEL_VERSION = "1.0.0"` constant in `replay_contract.py`
  - `CanonConfidenceScore.confidence_model_version` field wired end-to-end
  - `compute_canon_confidence(...)` accepts and propagates `confidence_model_version` argument
  - `CONFIDENCE_DELTA_REVIEW_THRESHOLD` and `CONFIDENCE_DELTA_REJECT_THRESHOLD` constants in `canon_confidence.py`
  - `confidence_delta()` and `confidence_delta_policy_outcome()` helpers implemented
  - Three new tests in `test_canon_confidence_x591.py` covering model version wiring, review, and reject delta policy paths
  - Documentation section "Confidence Model Versioning and Regression Policy" added to `docs/specs/runtime/canon-confidence.md`
- **Hardening delta:** No code changes required. Implementation is complete.

### 2026-04-12 14:00 - Reconciliation Note - X.5.9.13
- Baseline match: confidence model versioning contract fully expressed, deterministically tested, and documented.
- Residual gap: none.

---

## X.5.9.14 — Cross-Version Replay Compatibility Matrix (Reconcile + Harden)

### 2026-04-12 14:00 - Intake - X.5.9.14
- **Status:** Reconciled — implementation complete in X.5.9.12 without further code delta.
- **Reconciliation basis:** X.5.9.12 delivered all substantive compatibility work:
  - `REPLAY_SCHEMA_VERSION = "1.0.0"` constant in `replay_contract.py`
  - `schema_version` fields added to `ReplayContext`, `ReplayResult`, and `ProvenanceBundle`
  - `is_replay_schema_compatible(source, target)` function with semver-major boundary rule
  - `_parse_semver()` helper for deterministic version parsing
  - Harness schema guard: `is_replay_schema_compatible` checked early in `ReplayOrchestrator.run()` with deterministic rejection path and `replay.admissibility.schema_version_incompatible` diagnostic
  - `test_replay_contract_x590.py` extended: `test_schema_version_is_serialized`, `test_schema_version_compatibility_matrix` covering major boundaries
  - `test_replay_harness_x593.py` extended: `test_version_boundary_compatible_versions_replay_success`, `test_version_boundary_incompatible_versions_fail_deterministically`
  - Documentation section "Cross-Version Replay Compatibility Contract" added to `docs/specs/runtime/replay-contract.md`
- **Hardening delta:** No code changes required. Implementation is complete.

### 2026-04-12 14:00 - Reconciliation Note - X.5.9.14
- Baseline match: compatibility matrix semantics, boundary rules, and rejection path all implemented, tested, and documented.
- Residual gap: none.

---

## X.5.9.15 — Concurrency Nondeterminism to Governance Gate (Reconcile + Harden)

### 2026-04-12 14:00 - Intake - X.5.9.15
- **Status:** Reconciled — implementation complete in X.5.9.12 without further code delta.
- **Reconciliation basis:** X.5.9.12 delivered all substantive concurrency-governance gate work:
  - `ReplayMismatchDomain.CONCURRENCY_DRIFT` domain added to `replay_contract.py`
  - `MISMATCH_SEVERITY[CONCURRENCY_DRIFT] = 1.0` (maximum severity) in `canon_confidence.py`
  - `concurrency_drift_detected` degradation path applied in equivalence scoring
  - `governance_outcome_from_replay(report, approval_threshold=0.85)` helper in `replay_harness.py`: returns `"reject_or_escalate"` when any `CONCURRENCY_DRIFT` mismatch exists or confidence is below threshold
  - `test_concurrency_governance_integration_x5912.py` negative test: injects `CONCURRENCY_DRIFT` mismatch, asserts confidence < 0.85, asserts outcome = `"reject_or_escalate"`
  - Documentation section "Concurrency Nondeterminism and Governance Integration" added to `docs/guides/governance-integration.md`
- **Hardening delta:** No code changes required. Implementation is complete.

### 2026-04-12 14:00 - Reconciliation Note - X.5.9.15
- Baseline match: concurrency nondeterminism is a first-class governance domain with maximum severity, rejection-path helper, negative test coverage, and documentation.
- Residual gap: none.

---

## X.5.9.16 — Provider Simulation Fidelity Calibration (Reconcile + Harden)

### 2026-04-12 14:00 - Intake - X.5.9.16
- **Status:** Reconciled — implementation complete in X.5.9.12 without further code delta.
- **Reconciliation basis:** X.5.9.12 delivered all substantive fidelity work:
  - `chorais/runtime/provider_fidelity.py` (new): `normalized_distribution()`, `distribution_total_variation_distance()`, `evaluate_provider_fidelity()`, `ProviderFidelityReport`
  - TVD-based calibration metric with configurable threshold (default 0.15)
  - `test_provider_fidelity_x5912.py`: within-threshold pass test and out-of-threshold drift detection test
  - Documentation section "Provider Simulation Fidelity and Calibration" added to `docs/guides/test-infrastructure-guide.md`
- **Hardening delta:** No code changes required. Implementation is complete.

### 2026-04-12 14:00 - Reconciliation Note - X.5.9.16
- Baseline match: fidelity criterion (TVD ≤ 0.15), calibration utility, and regression test all in place.
- Residual gap: none.

---

## X.5.9.17 — Provenance Lifecycle (Reconcile + Harden)

### 2026-04-12 14:05 - Intake - X.5.9.17
- **Status:** Partially reconciled from X.5.9.12; hardening delta applied in this ticket.
- **Reconciliation basis:** X.5.9.12 delivered the compaction strategy and zlib compression baseline.
- **Hardening delta applied (X.5.9.17):** Updated `chorais/runtime/provenance_lifecycle.py` with zstd/zlib dual-algorithm support:
  - `try: import zstandard as _zstd_mod` with `_HAS_ZSTD` flag
  - `COMPRESSION_ALGORITHM = "zstd" if _HAS_ZSTD else "zlib"` — environment-adaptive constant
  - Algorithm marker scheme: `_ZLIB_MARKER = 0x01`, `_ZSTD_MARKER = 0x02` prepended to all compressed payloads for self-describing decompression
  - `compress_provenance_bundle(bundle)`: uses zstd (level 3) if available, else zlib (level 9); prefixes marker byte
  - `decompress_provenance_bundle(payload)`: reads marker byte to select correct decompressor; legacy raw-zlib fallback for payloads without marker
  - Backwards-compatible: old zlib payloads (without marker byte) are transparently recovered via zlib.decompress fallback
- **Test updates:** `test_provenance_lifecycle_x5912.py` updated:
  - Removed hard assertion `COMPRESSION_ALGORITHM == "zlib"`
  - Added `test_compression_marker_byte_identifies_algorithm`: asserts first byte is `_ZLIB_MARKER` or `_ZSTD_MARKER`, environment-consistent
  - Added `test_zlib_payloads_always_decompressible`: proves zlib-marked payloads decompressible in all environments

### 2026-04-12 14:05 - Validation Delta - X.5.9.17
- Targeted test execution:
  - Command: `python -m pytest tests/runtime_validation/test_provenance_lifecycle_x5912.py -q`
  - Result: **4 passed**
- Compression algorithm active in current env: `zstd` (zstandard installed)

### 2026-04-12 14:05 - Reconciliation Note - X.5.9.17
- Baseline match/delta: provenance lifecycle now uses best-available compression (zstd) with deterministic zlib fallback; payloads are self-describing via marker byte for cross-environment portability.
- Intentional divergence: compression level set to 3 for zstd (speed-ratio balance) vs level 9 for zlib (maximum compression legacy).
- Residual gap: none.

---

## X.5.9.18 — CI Confidence Delta Guardrails (New Work)

### 2026-04-12 14:30 - Intake - X.5.9.18
- **Status:** Implemented — new CI governance gate integrated into `run_ci_checks.sh`.
- **Scope:** Governance gate that fails CI when any golden scenario's live canon-confidence score diverges from its baseline fixture by more than the rejection threshold (>0.10). Warnings on review threshold (>0.05). Uses existing golden fixtures as baselines.

### 2026-04-12 14:30 - Implementation Delta - X.5.9.18

#### New Python Helper
Created `scripts/ci_confidence_delta.py`:
- Entry point: `main() -> int` (exit code 0 = pass, 1 = any reject)
- Loads baseline `CanonConfidenceScore` from `tests/replay_golden/fixtures/<scenario>/canon_confidence.json`
- Runs all positive golden scenarios live via `tests.replay_golden.scenarios.positive_cases()` + `run_case()`
- Computes delta and policy outcome per scenario using `confidence_delta()` and `confidence_delta_policy_outcome()` from `canon_confidence.py`
- Prints `[OK]` / `[WARN]` / `[FAIL]` per scenario with baseline score, live score, delta, and outcome
- Fails on any `reject` outcome; warns (no failure) on `review_required`

#### CI Script Update
Updated `scripts/run_ci_checks.sh`:
- Added `check_confidence_deltas()` bash function invoking `"$PYTHON_BIN" scripts/ci_confidence_delta.py`
- Called from main execution flow after existing test suite
- Thresholds documented inline: `>0.05` -> warn, `>0.10` -> fail

#### Test Suite
Created `tests/runtime_validation/test_ci_confidence_delta_x5918.py`:
- `test_all_positive_golden_scenarios_within_reject_threshold`: all current scenarios at 0.0 delta
- `test_allow_outcome_for_zero_delta`: synthetic allow path
- `test_review_required_outcome_for_moderate_delta`: synthetic review-required path
- `test_reject_outcome_for_large_delta`: synthetic reject path
- `test_all_golden_fixture_baselines_are_loadable`: fixture integrity check

### 2026-04-12 14:30 - Validation Delta - X.5.9.18
- Python helper smoke test:
	- Command: `python scripts/ci_confidence_delta.py`
	- Result: 5 scenarios, all `[OK]`, exit code 0
- Test suite validation:
	- Command: `python -m pytest tests/runtime_validation/test_ci_confidence_delta_x5918.py -q`
	- Result: **5 passed**
- Static validation: no errors in `scripts/ci_confidence_delta.py` or test file

### 2026-04-12 14:30 - Reconciliation Note - X.5.9.18
- Baseline match/delta: CI now has an explicit governance gate for confidence regression with documented thresholds and clear pass/warn/fail semantics.
- Intentional divergence: negative-scenario baseline fixtures are not included in CI delta check (negative cases have lower expected confidence by design, not regression).
- Residual gap: none.

---

## X.5.9.19 — Replay-Indexed Observability (New Work)

### 2026-04-12 14:45 - Intake - X.5.9.19
- **Status:** Implemented — new `replay_observability.py` module providing replay correlation utilities for runtime traces.
- **Scope:** Lightweight overlay that enriches runtime event streams with `replay_id` and `provenance_hash` metadata, enables extraction of correlation from stored traces for "replay this incident" workflows, and provides a `ReplayIndexedObservabilityReport` colocating operational metrics with replay correlation.

### 2026-04-12 14:45 - Implementation Delta - X.5.9.19

Created `chorais/runtime/replay_observability.py`:
- Constants: `REPLAY_ID_KEY`, `PROVENANCE_HASH_KEY`, `SCHEMA_VERSION_KEY`
- `ReplayCorrelationMetadata(replay_id, provenance_hash, schema_version)`:
	- `from_provenance(bundle) -> ReplayCorrelationMetadata`: derives deterministic correlation from `hash_provenance_bundle(bundle)` — same hash as the serialization/audit surface
- `enrich_trace_event(event, correlation) -> dict`: non-mutating; injects correlation keys into `metadata` sub-dict; non-dict events passed through unchanged
- `enrich_trace_events(events, correlation) -> list[dict]`: bulk enrichment
- `extract_replay_correlation(events) -> ReplayCorrelationMetadata | None`: scans for first enriched event; returns `None` for unenriched streams (enables "replay this incident" from stored event logs)
- `ReplayIndexedObservabilityReport`: frozen dataclass colocating observability fields with optional `replay_correlation`
- `build_replay_indexed_report(observability_report, correlation) -> ReplayIndexedObservabilityReport`: adapts any duck-typed observability report into the indexed form

#### Design Notes
- Does not modify `trace_governance.py` or `runtime_loop_observability.py` (overlay pattern, not intrusive change)
- Determinism preserved: `replay_id == hash_provenance_bundle(bundle)` which is already the stable canonical hash used by the audit surface
- No external dependencies beyond existing replay_contract module

#### Test Suite
Created `tests/runtime_validation/test_replay_observability_x5919.py`:
- `TestReplayCorrelationMetadata`: determinism, replay_id == provenance_hash, schema version carried
- `TestTraceEnrichment`: key injection, metadata preservation, non-dict passthrough, bulk enrichment, original-not-mutated
- `TestExtractReplayCorrelation`: from enriched stream, from unenriched stream, from empty stream, uses first enriched event
- `TestReplayIndexedObservabilityReport`: with/without correlation, end-to-end trace-to-replay linking

### 2026-04-12 14:45 - Validation Delta - X.5.9.19
- Command: `python -m pytest tests/runtime_validation/test_replay_observability_x5919.py -q`
- Result: **15 passed**
- Static validation: no errors in `chorais/runtime/replay_observability.py` or test file

### 2026-04-12 14:45 - Reconciliation Note - X.5.9.19
- Baseline match/delta: runtime traces can now carry canonical replay correlation identifiers with deterministic extraction and report colocalization; "replay this incident" workflow is fully supported via `extract_replay_correlation()`.
- Intentional divergence: enrichment is an overlay pattern by design - not modifying existing trace/observability modules avoids risk of breaking governance trace validation contracts.
- Residual gap: none.

---

## X.5.9.20 — Compliance-Grade Attestation (New Work)

### 2026-04-12 15:00 - Intake - X.5.9.20
- **Status:** Implemented — new `attestation.py` module providing Ed25519-based compliance-grade signing and verification for provenance bundles and canon-confidence scores.
- **Scope:** Key generation, deterministic signing, signature verification, serialisation round-trip, and tamper detection. Attestation bundles are self-contained, JSON-portable, and embeddable in audit records.
- **Crypto scheme:** Ed25519 (deterministic, no randomness at signing time, 32-byte keys, 64-byte signatures, lightweight).

### 2026-04-12 15:00 - Implementation Delta - X.5.9.20

Created `chorais/runtime/attestation.py`:
- Constants:
	- `ATTESTATION_FORMAT_VERSION = "1.0.0"` - bump for breaking format changes
	- `ATTESTATION_ALGORITHM = "Ed25519"` - canonical algorithm identifier written into every bundle
- `AttestationKeyPair(private_key, public_key, public_key_b64)`:
	- Key container; `public_key_b64` is URL-safe base64 of raw 32 bytes
- `AttestationBundle(attested_hash, attested_type, schema_version, signed_at, algorithm, format_version, signature_b64, public_key_b64)`:
	- Frozen, slots-based, JSON-serialisable
	- `public_key_b64` embeds verifier's public key so no pre-shared config is required
- `generate_key_pair() -> AttestationKeyPair`: Ed25519 key generation (use once, store private key securely)
- `sign_provenance_bundle(bundle, private_key) -> AttestationBundle`: signs `hash_provenance_bundle(bundle)` - deterministic for identical inputs; `signed_at` is UTC-second precision
- `sign_canon_confidence(score, private_key, schema_version) -> AttestationBundle`: signs score field + factors hash
- `verify_attestation(bundle) -> bool`: reconstructs signing payload, verifies Ed25519 signature; returns `False` (not raises) for all invalid inputs
- `serialize_attestation_bundle(bundle) -> dict`: plain JSON-safe dict
- `deserialize_attestation_bundle(data) -> AttestationBundle`: validates all required fields with `ValueError` on missing
- Internal: `_signing_payload(attested_hash, attested_type, signed_at) -> bytes`: canonical JSON of the signing statement (deterministic, excludes public key to prevent circular dependency)

#### Security properties
- Ed25519 signatures are deterministic: same private key + same payload -> same signature; no side-channel leakage from PRNG
- Signing payload does not include the public key (avoids circular construction), only the hash, type, timestamp, algorithm, and format version
- `verify_attestation` handles all invalid-input cases without raising, including corrupt base64, wrong key length, unknown algorithm, wrong format version

#### Test Suite
Created `tests/runtime_validation/test_attestation_x5920.py`:
- `TestKeyGeneration`: distinct pairs, 32-byte raw public key
- `TestSignProvenance`: returns bundle, verification succeeds, same provenance -> same hash
- `TestSignCanonConfidence`: confidence sign + verify round-trip
- `TestTamperDetection`: tampered hash, tampered signature, wrong public key, unknown algorithm -> all fail verification
- `TestSerialisationRoundTrip`: full round-trip, JSON-serialisable, missing field raises ValueError, verified after JSON round-trip

### 2026-04-12 15:00 - Validation Delta - X.5.9.20
- Command: `python -m pytest tests/runtime_validation/test_attestation_x5920.py -q`
- Result: **14 passed**
- Static validation: no errors in `chorais/runtime/attestation.py` or test file

### 2026-04-12 15:00 - Reconciliation Note - X.5.9.20
- Baseline match/delta: provenance bundles and confidence scores can now be signed with Ed25519, producing portable, self-verifying attestation bundles suitable for audit export and compliance reporting.
- Intentional divergence: private key management is the caller's responsibility; this module provides the cryptographic surface only, not key storage or rotation policy (intentionally deferred as deployment-environment concerns).
- Residual gap: none.

---

## X.5.9.13-X.5.9.20 — Final Regression Closure

### 2026-04-12 15:20 - Full Validation Delta
- Full validation command:
	- `python -m pytest tests/runtime_validation tests/replay_golden tests/concurrency -q`
- Initial result surfaced two pre-existing integration drifts:
	1. stale replay-golden fixtures after confidence/provenance contract evolution
	2. determinism contract schema path drift (`docs/specs/runtime_trace_schema.json` no longer present)
- Remediation applied:
	- regenerated replay-golden fixtures via `python -m tests.replay_golden.build_goldens`
	- updated determinism schema loader path in `chorais/runtime/determinism_contract.py` to prefer `docs/specs/runtime/runtime_trace_schema.json` with backward-compatible fallback

### 2026-04-12 15:20 - Final Validation Result
- Replay goldens:
	- `python -m pytest tests/replay_golden/test_replay_goldens_x599.py -q`
	- Result: **5 passed, 25 subtests passed**
- Validation harness regression:
	- `python -m pytest tests/runtime_validation/test_validation_harness_x549b.py -q`
	- Result: **7 passed**
- Full tranche suite:
	- `python -m pytest tests/runtime_validation tests/replay_golden tests/concurrency -q`
	- Result: **154 passed, 62 subtests passed**

### 2026-04-12 15:20 - Closure Note
- X.5.9.13 through X.5.9.20 is now fully implemented, reconciled, and regression-clean.
- Session log now includes ticket-by-ticket intake, implementation, validation, and reconciliation records for the entire mini-tranche.

