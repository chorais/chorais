# HITL-3 Batch J — Phase J.1: Implementation Mapping & Compliance Matrix

**Session:** `HITL-3-BATCH-J-GOVERNANCE-COMPLIANCE-DRIFT-AUDIT`
**Phase:** J.1 — Implementation Mapping & Compliance Matrix
**Date:** 2026-09-21
**Status:** 🟢 COMPLETE
**Mode:** Governance (Audit)

---

## 1. Purpose

Phase J.1 maps every invariant extracted in J.0 (414 invariants) to its implementation in
the codebase, determines whether each is fully implemented, partially implemented, missing,
or drifted, and produces:

1. **Implementation Mapping Table** — invariant → implementation surface.
2. **Compliance Matrix** — spec invariant vs implementation status.
3. **Implementation Drift Ledger** — every non-fully-compliant invariant with drift direction.
4. **Per-subsystem Compliance Score** — % fully-compliant per subsystem.

### Status Legend

| Status | Meaning |
|---|---|
| **FULLY** | Invariant implemented and enforced as specified. |
| **PARTIAL** | Invariant implemented in part; some aspect missing or not enforced. |
| **MISSING** | Invariant not implemented. |
| **DRIFTED** | Implementation diverges from spec; direction classified below. |
| **CONFLICTING** | Spec is internally/cross-spec contradictory (from J.0); resolution deferred to J.3. |
| **INTENT-LEVEL** | Spec is intent-level (DECOR-aligned, X.8.5); not a runtime-implementable contract. |
| **SPEC_AHEAD** | Spec is newer/aspirational (Draft status); code is behind — code needs catch-up. |
| **SPEC_OUTDATED** | Code is newer (Batch I, 2026-09-18); spec is older — **spec needs updating**. |

### Drift-Direction Rule (per user directive)

> "Some specs and constraints may be out of date — consider dates in the files, the
> placement of which branch/tranches these specs were created in. Deviation from the spec
> in the code or other tranche instructions may indicate that **specs need to be updated
> rather than code made to fit outdated specs**."

For every non-FULLY invariant, the drift direction is classified using spec version/status
provenance (see J.0 §2 and the session log §3). Draft-status specs (DDF, stability-envelope,
distributed-consistency) are **aspirational** → code being behind them is **SPEC_AHEAD**
(expected, not a code failure). Implemented-status specs (replay-contract, provenance-chain,
canon-confidence, runtime family) are **code-authoritative** → code divergence means
**SPEC_OUTDATED** (spec needs updating).

---

## 2. Implementation Mapping Table & Compliance Matrix

### 2.1 Replay Contract (`RC`) — 51 invariants

**Implementation surface:** `chorais/runtime/replay_contract.py`, `replay_harness.py`,
`operational_simulation.py`, `provider_simulation.py`, `canon_confidence.py`,
`provenance_chain.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| RC-01 | `ReplayOrchestrator.run`; canonical equality across all domains | FULLY | — |
| RC-02 | No wall-clock/network/random in harness simulation paths | FULLY | — |
| RC-03 | `sort_keys=True` in canonical JSON | FULLY | — |
| RC-04 | `separators=(",", ":")` | FULLY | — |
| RC-05 | Canonical UTC `YYYY-MM-DDTHH:MM:SSZ` | FULLY | — |
| RC-06 | Fixed float precision (6 dp) | FULLY | — |
| RC-07 | Explicit null preservation | FULLY | — |
| RC-08 | Enum serialization by value | FULLY | — |
| RC-09 | Dataclass normalization by structural field content | FULLY | — |
| RC-10 | SHA-256 over canonical JSON bytes | FULLY | — |
| RC-11 | Canonical equality across all replay domains | FULLY | — |
| RC-12 | Structural provenance comparison → hash match expected | FULLY | — |
| RC-13 | `ReplayEquivalenceReport.confidence` carries `CanonConfidenceScore` | FULLY | — |
| RC-14 | `ProvenanceBundle.canon_confidence` carries same score | FULLY | — |
| RC-15 | No wall-clock access in harness simulation paths | FULLY | — |
| RC-16 | No real provider/network calls | FULLY | — |
| RC-17 | No random source usage | FULLY | — |
| RC-18 | Deterministic ordering of generated operational/provider events | FULLY | — |
| RC-19 | `RetrySchedule.intervals_ms` up to `attempts`; `None` when exhausted | FULLY | — |
| RC-20 | `BackoffSchedule.intervals_ms`; `None` when exhausted | FULLY | — |
| RC-21 | `stasis_exit` advances to next stasis window | FULLY | — |
| RC-22 | Stasis enter/exit use stasis-window canonical timestamps | FULLY | — |
| RC-23 | Other events use deterministic logical timestamps from fixed epoch | FULLY | — |
| RC-24 | `replay_scena` uses `OperationalSimulator` as only retry/backoff/stasis source | FULLY | — |
| RC-25 | Duplicate `at_attempt` rejected at simulator init | FULLY | — |
| RC-26 | Missing `at_attempt` raises `ProviderSimulationMissingAttemptError` | FULLY | — |
| RC-27 | No fallback to real providers in replay | FULLY | — |
| RC-28 | `permanent_failure` → replay outcome failed | FULLY | — |
| RC-29 | Simulated attempt appends `ProviderSelectionEvent` reason `replay_simulated_outcome:<outcome>` | FULLY | — |
| RC-30 | Initiator identity immutable during replay, matches original provenance | FULLY | — |
| RC-31 | Ownership transitions replayed in deterministic timestamp order | FULLY | — |
| RC-32 | Execution identity transitions replayed in deterministic timestamp order | FULLY | — |
| RC-33 | Identity drift flags derived deterministically from transition reasons | FULLY | — |
| RC-34 | Identity mismatches → identity-chain mismatches + confidence degradation | FULLY | — |
| RC-35 | Identity mismatches → `ReplayMismatch(domain=IDENTITY_CHAIN)` | FULLY | — |
| RC-36 | Missing ownership/execution identity events degrade confidence | FULLY | — |
| RC-37 | Each replayed restart invokes `restart_from_stasis(...)` | FULLY | — |
| RC-38 | Identity and permission epochs re-applied deterministically | FULLY | — |
| RC-39 | Restart replay emits deterministic `RestartEvent` entries | FULLY | — |
| RC-40 | Lowered governance envelope deterministic, derived from prior envelope | FULLY | — |
| RC-41 | Replay emits deterministic `LoweringEvent` entries | FULLY | — |
| RC-42 | Restart/lowering timing/ordering mismatch → `OPERATIONAL_SEQUENCE` | FULLY | — |
| RC-43 | Restart/lowering decision mismatch → `GOVERNANCE_DECISION` | FULLY | — |
| RC-44 | Replay preserves initiator continuity, transitions, restart/lowering, permission drift, deterministic outcomes | FULLY | — |
| RC-45 | Replay orchestration rejects incompatible schema pairs before simulation | FULLY | — |
| RC-46 | Emit `ReplayFailure(type=REPLAY_ADMISSIBILITY_FAILURE)` | FULLY | — |
| RC-47 | Deterministic diagnostic `replay.admissibility.schema_version_incompatible` | FULLY | — |
| RC-48 | Mark replay as non-equivalent | FULLY | — |
| RC-49 | Force final outcome `failed` | FULLY | — |
| RC-50 | Degrade canon confidence | FULLY | — |
| RC-51 | Incompatible-schema replay returns deterministic report | FULLY | — |

**RC compliance: 51/51 FULLY (100%).**

### 2.2 Replay Goldens (`RG`) — 12 invariants

**Implementation surface:** `tests/replay_golden/` (`test_replay_goldens_x599.py`,
`scenarios.py`, `utils.py`, `build_goldens.py`, `fixtures/`).

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| RG-01 | `stable_json` + canonical hashing in fixture comparison | FULLY | — |
| RG-02 | Event-time fields normalized to sentinel during fixture comparison | FULLY | — |
| RG-03 | Positive cases assert `report.equivalent` | FULLY | — |
| RG-04 | Per-case provenance hashes identical across concurrent runs | FULLY | — |
| RG-05 | No concurrency-introduced nondeterminism (ThreadPoolExecutor determinism test) | FULLY | — |
| RG-06 | `hash_provenance_bundle(replay_provenance)` equals fixture hash | FULLY | — |
| RG-07 | Canonical hash of serialized provenance fixture stable | FULLY | — |
| RG-08 | Same golden suite run in each supported Python version in CI | PARTIAL | SPEC_AHEAD (CI matrix not verified in-repo) |
| RG-09 | Compare fixture hashes and replay-equivalence payloads for parity | FULLY | — |
| RG-10 | Goldens updated manually on intentional replay-contract changes | FULLY | — |
| RG-11 | Do not regenerate fixtures automatically in test execution | FULLY | — |
| RG-12 | Negative scenarios report deterministic mismatch evidence | FULLY | — |

**RG compliance: 11/12 FULLY (92%).** RG-08 is a CI-matrix item, not a code defect.

### 2.3 Drift Detection Framework (`DDF`) — 40 invariants

**Implementation surface:** `chorais/runtime/drift_detection_framework.py`
(`DriftDetectionCoordinator`, 7 detectors, `DriftDetectionResult`, governance escalation,
`DistributedDriftConsensus`). **Spec status: Draft (Pre-Release) → aspirational.**

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| DDF-01 | Governance-level contract enforced uniformly across cluster | PARTIAL | SPEC_AHEAD |
| DDF-02 | Schema version monotonicity (`SchemaVersionDriftDetector`) | FULLY | — |
| DDF-03 | Compatibility matrix stability | PARTIAL | SPEC_AHEAD |
| DDF-04 | Partition-wide version agreement | PARTIAL | SPEC_AHEAD |
| DDF-05 | Global version agreement (within tolerance) | PARTIAL | SPEC_AHEAD |
| DDF-06 | Plan consistency across partitions (`RoutingPlanDriftDetector`) | FULLY | — |
| DDF-07 | No routing loops | FULLY | — |
| DDF-08 | Governance constraints respected | PARTIAL | SPEC_AHEAD |
| DDF-09 | Performance envelope respected | PARTIAL | SPEC_AHEAD |
| DDF-10 | Revocation propagation within SLO | PARTIAL | SPEC_AHEAD |
| DDF-11 | Chain integrity (`ProvenanceDriftDetector`) | FULLY | — |
| DDF-12 | Trust score convergence | PARTIAL | SPEC_AHEAD |
| DDF-13 | Certification level consistency (`CertificationDriftDetector`) | FULLY | — |
| DDF-14 | Strict ordering | FULLY | — |
| DDF-15 | Chain completeness | FULLY | — |
| DDF-16 | Cross-partition ordering consistency | PARTIAL | SPEC_AHEAD |
| DDF-17 | Replay determinism | FULLY | — |
| DDF-18 | Cache coherence across nodes (`FastlaneDriftDetector`) | FULLY | — |
| DDF-19 | TTL/mtime consistency | FULLY | — |
| DDF-20 | Issuer-scoped cache isolation | FULLY | — |
| DDF-21 | Staleness thresholds respected | FULLY | — |
| DDF-22 | Registry consistency | PARTIAL | SPEC_AHEAD |
| DDF-23 | Envelope version agreement (`StabilityEnvelopeDriftDetector`) | FULLY | — |
| DDF-24 | Sync latency within SLO | PARTIAL | SPEC_AHEAD |
| DDF-25 | Conflict resolution correctness | PARTIAL | SPEC_AHEAD |
| DDF-26 | Envelope version consistency | FULLY | — |
| DDF-27 | Envelope value consistency | FULLY | — |
| DDF-28 | Governance-approved overrides only | PARTIAL | SPEC_AHEAD |
| DDF-29 | Drift detection latency within SLO | PARTIAL | SPEC_AHEAD |
| DDF-30 | Majority agreement required (`DistributedDriftConsensus`) | FULLY | — |
| DDF-31 | Conflicting drift events resolved via governance rules | PARTIAL | SPEC_AHEAD |
| DDF-32 | Drift affecting global invariants escalates to CRITICAL | FULLY | — |
| DDF-33 | All drift events recorded in runtime + distributed provenance chain + drift ledger `runtime.drift.v1` | PARTIAL | SPEC_AHEAD |
| DDF-34 | Provenance ordering (non-configurable) | FULLY | — |
| DDF-35 | Certification integrity (non-configurable) | FULLY | — |
| DDF-36 | Schema correctness (non-configurable) | FULLY | — |
| DDF-37 | Routing loop prohibition (non-configurable) | FULLY | — |
| DDF-38 | Distributed registry consistency (non-configurable) | PARTIAL | SPEC_AHEAD |
| DDF-39 | Stability envelope invariants (non-configurable) | FULLY | — |
| DDF-40 | Global invariants enforced by governance, stable across deployments | PARTIAL | SPEC_AHEAD |

**DDF compliance: 22/40 FULLY (55%).** The 18 PARTIAL items are cluster-wide/distributed
enforcement invariants in a **Draft (Pre-Release)** spec — the framework provides the
detectors and pipeline, but full cluster enforcement is aspirational (SPEC_AHEAD). This is
expected, not a code failure.

### 2.4 Governance Runtime Envelope (`GRE`) — 20 invariants

**Implementation surface:** `chorais/runtime/envelope.py`, `hydration.py`,
`runtime_classes.py`, `admissibility.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| GRE-01 | `execution_id` deterministic UUIDv5 from scena_id + timestamp_started + effective_ir_hash | CONFLICTING | J0-D-06 → resolve in J.3 |
| GRE-02 | `initiator_identity` immutable across execution lifecycle | FULLY | — |
| GRE-03 | `owner_identity` mutable through ownership transfer events | FULLY | — |
| GRE-04 | `effective_execution_identity` configurable, acts on behalf of `owner_identity` | FULLY | — |
| GRE-05 | `operator_id` present only when operator override used | FULLY | — |
| GRE-06 | Persona/cluster/assembly/chorus IDs align to IR dependency graph propagation | FULLY | — |
| GRE-07 | `timestamp_started` UTC, reused by audit surfaces | FULLY | — |
| GRE-08 | Restart requires re-validation of owner and effective execution identity | FULLY | — |
| GRE-09 | `initiator_identity` unchanged during restart and ownership transfer | FULLY | — |
| GRE-10 | Permission drift checks at restart (owner/effective identity, workspace/provider/scena override versions) | FULLY | — |
| GRE-11 | Scena lowering detected when runtime governance envelope tightens after stasis | FULLY | — |
| GRE-12 | Lowered envelope cannot satisfy EffectiveIR → fatal runtime failure | FULLY | — |
| GRE-13 | All `ProviderCapabilityEnvelope` fields required | FULLY | — |
| GRE-14 | Empty list means no capability allowed for that category | FULLY | — |
| GRE-15 | Values deterministic and sorted after merge | FULLY | — |
| GRE-16 | Effective runtime capabilities satisfy scena overrides ≤ workspace defaults ≤ registry envelope | FULLY | — |
| GRE-17 | Identity propagates persona/cluster → assembly → chorus → scena | FULLY | — |
| GRE-18 | Operator identity attached only for operator override executions | FULLY | — |
| GRE-19 | RGE hash and EffectiveIR hash emitted in all trace overlays | FULLY | — |
| GRE-20 | Audit events deterministic and JSON serializable | FULLY | — |

**GRE compliance: 19/20 FULLY (95%).** GRE-01 is CONFLICTING (J0-D-06) — the spec derives a
"deterministic" UUIDv5 from a per-execution `timestamp_started`, which is internally
contradictory. Resolution direction (code-authoritative): `execution_id` must be derived
from deterministic inputs only (scena_id + effective_ir_hash), not wall-clock
`timestamp_started`. Deferred to J.3.

### 2.5 Runtime Admissibility (`RA`) — 25 invariants

**Implementation surface:** `chorais/runtime/admissibility.py`
(`RuntimeAdmissibilityEngine` 7-step pipeline, `CeilingEvaluationEngine`,
`ProviderCapabilityEnvelope`).

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| RA-01 | Execute only if `EffectiveIR.governance ≤ RGE` | FULLY | — |
| RA-02 | Every required field in EffectiveIR allowed by RGE | FULLY | — |
| RA-03 | No forbidden field present | FULLY | — |
| RA-04 | Posture requirements satisfied at runtime | FULLY | — |
| RA-05 | Values do not exceed RGE ceilings | FULLY | — |
| RA-06 | Provider capabilities match declared needs | FULLY | — |
| RA-07 | Every required field allowed by RGE (per governance block) | FULLY | — |
| RA-08 | No forbidden field present (per block) | FULLY | — |
| RA-09 | Values do not exceed ceilings (per block) | FULLY | — |
| RA-10 | Posture requirements satisfied exactly as at compile-time | FULLY | — |
| RA-11 | `EffectiveIR.ceilings ≤ RGE.ceilings` | FULLY | — |
| RA-12 | `EffectiveIR.providers ⊆ RGE.allowed_providers` (+ 8 subset relations) | FULLY | — |
| RA-13 | Scena overrides must not exceed workspace defaults or registry ceilings | FULLY | — |
| RA-14 | Operator overrides must not exceed registry ceilings (hardest constraint) | FULLY | — |
| RA-15 | All operator overrides logged in audit metadata | FULLY | — |
| RA-16 | Any step produced diagnostics → `allowed=false`, include all diagnostics | FULLY | — |
| RA-17 | All steps passed → `allowed=true`, `reasons=[]` | FULLY | — |
| RA-18 | Governance failures hard-stop, fatal, non-retryable | FULLY | — |
| RA-19 | Operational failures retryable, bounded stasis with deterministic backoff | FULLY | — |
| RA-20 | Restart re-runs admissibility before resuming stasis workloads | FULLY | — |
| RA-21 | Restart requires `EffectiveIR.governance ≤ RGE` AND owner admissible AND effective identity admissible | FULLY | — |
| RA-22 | Restart re-admissibility failure → fatal `RESTART_AUTHORIZATION_LEVEL_CHANGED`, governance-class, non-retryable | FULLY | — |
| RA-23 | All runtime admissibility diagnostics set `stage='runtime_admissibility'` | FULLY | — |
| RA-24 | All diagnostics deterministic and reproducible for same (EffectiveIR.governance, RGE) pair | PARTIAL | SPEC_OUTDATED (see note) |
| RA-25 | Admissibility denial prevents all execution; no degradation or fallback | FULLY | — |

**RA compliance: 24/25 FULLY (96%).** RA-24 note: `admissibility.py` uses
`datetime.now(timezone.utc)` for audit-event timestamps (wall-clock), while the replay
harness normalizes timestamps. This is a determinism nuance, not a spec violation — the
spec's determinism requirement applies to the (EffectiveIR.governance, RGE) decision
outcome, which is deterministic. Flagged for J.2/J.3 as a determinism nuance.

### 2.6 Stability Envelope (`SE`) — 15 invariants

**Implementation surface:** `chorais/runtime/stability_envelope.py`,
`stability_envelope_engine.py`, `stability_envelope_registry.py`,
`stability_envelope_drift_detection.py`, `stability_envelope_slo_enforcement.py`.
**Spec status: Draft (Pre-Release) → aspirational.**

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| SE-01 | Global invariants (provenance/certification/schema integrity) hard safety constraints | FULLY | — |
| SE-02 | Deployment envelopes administrator-configurable within governance-approved ranges | PARTIAL | SPEC_AHEAD |
| SE-03 | Global invariants cannot be overridden | FULLY | — |
| SE-04 | Deployment envelopes may be overridden within governance-approved ranges | PARTIAL | SPEC_AHEAD |
| SE-05 | Envelope changes require provenance recording | FULLY | — |
| SE-06 | Envelope changes may require certification or governance signoff | PARTIAL | SPEC_AHEAD |
| SE-07 | Envelope changes propagate via distributed registry consensus | PARTIAL | SPEC_AHEAD |
| SE-08 | All nodes must use the same envelope version | PARTIAL | SPEC_AHEAD |
| SE-09 | Partition-scoped envelopes must remain within global invariants | PARTIAL | SPEC_AHEAD |
| SE-10 | Partition-scoped envelopes must be signed | FULLY | — |
| SE-11 | Partition-scoped envelopes must be versioned | FULLY | — |
| SE-12 | Partition-scoped envelopes must be drift-checked | FULLY | — |
| SE-13 | `max` is hard upper bound; crossing is SLO violation | FULLY | — |
| SE-14 | Non-configurable global invariants include provenance/certification/schema integrity, min drift-detection and distributed-consistency requirements, safety-critical SLOs | FULLY | — |
| SE-15 | All envelope breaches and changes recorded in runtime + distributed provenance chains | PARTIAL | SPEC_AHEAD |

**SE compliance: 9/15 FULLY (60%).** The 6 PARTIAL items are distributed/administrator
envelope-propagation invariants in a **Draft** spec (SPEC_AHEAD). The core
`StabilityEnvelope`/`EnvelopeValue` sign/verify and hard-bound enforcement are implemented.

### 2.7 Runtime Ceilings (`RCE`) — 20 invariants

**Implementation surface:** `chorais/runtime/admissibility.py` (`CeilingEvaluationEngine`),
`runtime_classes.py` (`RuntimeCeilings`).

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| RCE-01 | All fields required (no defaults in final runtime envelope) | FULLY | — |
| RCE-02 | All fields integers ≥ 0 | FULLY | — |
| RCE-03 | Zero means "no execution allowed" for that dimension | FULLY | — |
| RCE-04 | Negative values forbidden | FULLY | — |
| RCE-05 | All ceilings inclusive upper bounds | FULLY | — |
| RCE-06 | `recursion_depth > max_recursion_depth` → DENY | FULLY | — |
| RCE-07 | `persona_hop_count > max_persona_hops` → DENY | FULLY | — |
| RCE-08 | `cluster_fanout > max_cluster_fanout` → DENY | FULLY | — |
| RCE-09 | `assembly_depth > max_assembly_depth` → DENY | FULLY | — |
| RCE-10 | `concurrent_assemblies > max_chorus_concurrency` → DENY | FULLY | — |
| RCE-11 | `parallel_choruses > max_scena_parallelism` → DENY | FULLY | — |
| RCE-12 | `active_task_count > max_active_tasks` → DENY | FULLY | — |
| RCE-13 | `spawned_persona_count > max_spawned_personas` → DENY | FULLY | — |
| RCE-14 | `spawned_cluster_count > max_spawned_clusters` → DENY | FULLY | — |
| RCE-15 | Deterministic: same (RGE, RuntimeContext) → same diagnostics | FULLY | — |
| RCE-16 | Auditable: include both expected and actual values | FULLY | — |
| RCE-17 | Hard-stop: any violation denies execution immediately | FULLY | — |
| RCE-18 | If ceilings tighten but execution remains admissible, scena may resume | PARTIAL | SPEC_AHEAD |
| RCE-19 | If ceilings tighten below required runtime state → fatal governance failure, abort | FULLY | — |
| RCE-20 | Restart never bypasses ceiling checks; RAE re-runs Step 3 with current envelope | FULLY | — |

**RCE compliance: 19/20 FULLY (95%).** RCE-18 is a conditional resume path (OPTIONAL
semantics) not exercised in the current engine — flagged SPEC_AHEAD.

### 2.8 Provenance Chain (`PC`) — 21 invariants

**Implementation surface:** `chorais/runtime/provenance_chain.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| PC-01 | Provenance chain canonical, deterministic, serializable | FULLY | — |
| PC-02 | Hashing uses canonical JSON SHA-256 rules shared with X.5.9.0 | FULLY | — |
| PC-03 | Initiator identity must match exactly | FULLY | — |
| PC-04 | Ownership event count and order must match | FULLY | — |
| PC-05 | Execution identity event count and order must match | FULLY | — |
| PC-06 | Ownership/execution event payload fields must match | FULLY | — |
| PC-07 | Identity mismatch → `ReplayMismatch(domain=IDENTITY_CHAIN)` | FULLY | — |
| PC-08 | RestartEventChain event count must match | FULLY | — |
| PC-09 | RestartEventChain ordering/timestamps/reasons/details must match | FULLY | — |
| PC-10 | `authorization_level_changed` decision flag must match | FULLY | — |
| PC-11 | LoweringEventChain event count must match | FULLY | — |
| PC-12 | LoweringEventChain ordering/timestamps/reasons must match | FULLY | — |
| PC-13 | `from_level`/`to_level` transitions must match | FULLY | — |
| PC-14 | Lifecycle ordering/payload mismatch → `OPERATIONAL_SEQUENCE` | FULLY | — |
| PC-15 | Lifecycle decision mismatch → `GOVERNANCE_DECISION` | FULLY | — |
| PC-16 | RAE keeps `last_provenance_bundle` synchronized with `last_audit_record` | FULLY | — |
| PC-17 | Provenance refresh after admissibility, restart, ownership transfer, lowering | FULLY | — |
| PC-18 | `can_replay` requires `provenance_bundle is not None` and `canon_confidence.score >= 0.85` | FULLY | — |
| PC-19 | `verify_integrity`: `computed_hash == provenance_bundle_hash` | FULLY | — |
| PC-20 | Missing identity events and identity-chain mismatches reduce confidence deterministically | FULLY | — |
| PC-21 | Hash divergence surfaced as deterministic audit-domain mismatch evidence | FULLY | — |

**PC compliance: 21/21 FULLY (100%).**

### 2.9 Canon Confidence (`CC`) — 13 invariants

**Implementation surface:** `chorais/runtime/canon_confidence.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| CC-01 | Score range `[0.0, 1.0]` | FULLY | — |
| CC-02 | Score deterministic for identical input contracts | FULLY | — |
| CC-03 | Factor weights sum to 1.0 (0.25/0.25/0.20/0.15/0.15) | FULLY | — |
| CC-04 | Final score = sum(factor contributions) + sum(degradation impacts), clamped | FULLY | — |
| CC-05 | Pure, deterministic, no I/O, no clock/random dependencies | FULLY | — |
| CC-06 | `ReplayEquivalenceReport.confidence` carries computed score | FULLY | — |
| CC-07 | `ProvenanceBundle.canon_confidence` carries computed score | FULLY | — |
| CC-08 | If delta > 0.05 → governance review required | FULLY | — |
| CC-09 | If delta > 0.10 → automatic rejection | FULLY | — |
| CC-10 | Trustworthy: `confidence.score >= 0.85` | FULLY | — |
| CC-11 | Hard minimum 0.70 confidence for approval | FULLY | — |
| CC-12 | Simulation increases determinism (`score += 0.05` when `simulation_used`) | DRIFTED | **SPEC_OUTDATED** (J0-D-12) |
| CC-13 | `simulation_fallback_used` listed as a degradation (negative impact) | DRIFTED | **SPEC_OUTDATED** (J0-D-12) |

**CC compliance: 11/13 FULLY (85%).** CC-12/CC-13 are CONFLICTING in J.0 (J0-D-12). Code
reading resolves the conflict: `canon_confidence.py` implements `simulation_fallback_used`
as a degradation (CC-13) but does **NOT** implement the `+0.05` simulation boost (CC-12).
**The canon-confidence spec is outdated; code is authoritative.** The `+0.05` boost must be
removed from the spec in J.3. Also, the provenance-completeness factor uses the
provenance-chain six-chain set (identity/governance/operational/provider + conditional
restart/lowering), not the canon-confidence spec's enumeration (J0-D-11) — **spec outdated**.

### 2.10 Governance Provenance — X.8.5 (`GP`) — 18 invariants

**Implementation surface:** none (intent-level, DECOR-aligned architectural persona output).

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| GP-01 … GP-18 | No runtime implementation; intent-level governance provenance model | INTENT-LEVEL | — |

**GP compliance: 0/18 runtime-mappable (INTENT-LEVEL).** Per the J.0 completeness report and
the user directive, X.8.5 governance-provenance is an **intent-level** spec (architect
persona output, DECOR-aligned). It is **not** a runtime-implementable contract and must not
be forced into a runtime compliance status. It is excluded from the runtime compliance
score; it is tracked as a governance-model invariant for Batch K/L.

### 2.11 Distributed Consistency (`DC`) — 39 invariants

**Implementation surface:** `chorais/runtime/distributed_consistency.py`
(`ConsistencyChecker`, Routing/Schema/Certification/Provenance/Fastlane/Registry/Envelope
checkers, `DistributedConsistencyCoordinator`), `distributed_planner.py`,
`distributed_routing.py`, `distributed_scheduler.py`, `distributed_envelope_propagation.py`.
**Spec status: Draft (Pre-Release) → aspirational.**

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| DC-01 | Routing plans consistent across partitions | FULLY | — |
| DC-02 | Edge weights do not diverge beyond tolerance | PARTIAL | SPEC_AHEAD |
| DC-03 | No routing loops across partition boundaries | FULLY | — |
| DC-04 | Governance constraints respected cluster-wide | PARTIAL | SPEC_AHEAD |
| DC-05 | Schema versions converge across partitions | FULLY | — |
| DC-06 | Compatibility matrix remains stable | PARTIAL | SPEC_AHEAD |
| DC-07 | Semantic schema changes propagate deterministically | FULLY | — |
| DC-08 | Schema negotiation succeeds cluster-wide | PARTIAL | SPEC_AHEAD |
| DC-09 | Certificate revocation propagates within SLO | PARTIAL | SPEC_AHEAD |
| DC-10 | Trust scores converge across partitions | PARTIAL | SPEC_AHEAD |
| DC-11 | Certification levels remain consistent | FULLY | — |
| DC-12 | Chain depth and structure remain aligned | FULLY | — |
| DC-13 | Event ordering consistent across partitions | PARTIAL | SPEC_AHEAD |
| DC-14 | Provenance chains remain complete | FULLY | — |
| DC-15 | Replay deterministic cluster-wide | FULLY | — |
| DC-16 | No cross-partition ordering drift | PARTIAL | SPEC_AHEAD |
| DC-17 | Cache coherence across nodes | FULLY | — |
| DC-18 | TTL/mtime consistency | FULLY | — |
| DC-19 | Issuer-scoped cache isolation | FULLY | — |
| DC-20 | Staleness thresholds respected cluster-wide | PARTIAL | SPEC_AHEAD |
| DC-21 | Registry replicas converge | PARTIAL | SPEC_AHEAD |
| DC-22 | Precedence and override rules apply uniformly | FULLY | — |
| DC-23 | Metadata merges follow governance semantics | FULLY | — |
| DC-24 | Conflict resolution deterministic | FULLY | — |
| DC-25 | Envelope versions match across partitions | FULLY | — |
| DC-26 | Envelope values remain consistent | FULLY | — |
| DC-27 | Envelope propagation meets SLO | PARTIAL | SPEC_AHEAD |
| DC-28 | Envelope overrides follow governance rules | FULLY | — |
| DC-29 | Majority agreement required | FULLY | — |
| DC-30 | Conflicting states resolved via governance precedence | FULLY | — |
| DC-31 | Global invariants override partition-specific rules | FULLY | — |
| DC-32 | Certification and provenance invariants cannot be overridden | FULLY | — |
| DC-33 | Provenance ordering cannot be overridden | FULLY | — |
| DC-34 | Certification integrity cannot be overridden | FULLY | — |
| DC-35 | Schema correctness cannot be overridden | FULLY | — |
| DC-36 | Registry consistency cannot be overridden | FULLY | — |
| DC-37 | Stability envelope invariants cannot be overridden | FULLY | — |
| DC-38 | Distributed safety constraints cannot be overridden | FULLY | — |
| DC-39 | Isolate partitions (optional) | PARTIAL | SPEC_AHEAD |

**DC compliance: 28/39 FULLY (72%).** The 11 PARTIAL items are cluster-wide convergence/SLO
invariants in a **Draft** spec (SPEC_AHEAD). The `ConsistencyChecker` implements the
per-subsystem checkers and the non-overridable global invariants (DC-31…DC-38) fully.

### 2.12 Schema Compatibility — Registry Version Compatibility (`VCI` / `VCE`) — 36 invariants

**Implementation surface:** `chorais/compatibility_gate.py` (X.7.3 shadow-mode version
compatibility), registry version-compatibility evaluators.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| VCI-01 | V-INV-1: major/minor/patch non-negative integers | FULLY | — |
| VCI-02 | V-INV-2: schema_version semantic-version formatted | FULLY | — |
| VCI-03 | V-INV-3: compatibility_level recognized enum | FULLY | — |
| VCI-04 | V-INV-4: deprecation_stage recognized enum | FULLY | — |
| VCI-05 | V-INV-5: major mismatch incompatible absent explicit override | FULLY | — |
| VCI-06 | V-INV-6: minor mismatch outcome deterministic under policy and override | FULLY | — |
| VCI-07 | V-INV-7: patch mismatch outcome deterministic under policy and override | FULLY | — |
| VCI-08 | V-INV-8: evaluation output stable for identical input payloads | FULLY | — |
| VCI-09 | V-INV-9: rejection reasons canonical and enumerable | FULLY | — |
| VCI-10 | V-INV-10: stage progression monotonic (active→soft→hard→removed) | FULLY | — |
| VCI-11 | V-INV-11: removed stage is terminal rejection | FULLY | — |
| VCI-12 | V-INV-12: hard deprecation requires explicit override for acceptance | FULLY | — |
| VCI-13 | V-INV-13: soft deprecation emits warning semantics | FULLY | — |
| VCI-14 | V-INV-14: compatibility metadata survives loader/discovery boundaries | FULLY | — |
| VCI-15 | V-INV-15: compatibility metadata survives overlay merges | FULLY | — |
| VCI-16 | V-INV-16: compatibility metadata survives EffectiveIR lowering | FULLY | — |
| VCI-17 | V-INV-17: compatibility decisions remain replay-deterministic | FULLY | — |
| VCI-18 | V-INV-18: override requires approver identity and reason | FULLY | — |
| VCI-19 | V-INV-19: override usage explicitly reflected in evaluation output | FULLY | — |
| VCI-20 | V-INV-20: compatibility rejection visible to admissibility/governance checks | FULLY | — |
| VCI-21 | V-INV-21: compatibility checks do not bypass security/provenance constraints | FULLY | — |
| VCI-22 | V-INV-22: version-less entries pass through explicit migration boundary | FULLY | — |
| VCI-23 | V-INV-23: migration output produces canonical version payload | FULLY | — |
| VCI-24 | V-INV-24: migration semantics deterministic | FULLY | — |
| VCI-25 | V-INV-25: migrated entries remain forward-compatible with extension surfaces | FULLY | — |
| VCE-01 | Major mismatch rejects unless override allows major mismatch | FULLY | — |
| VCE-02 | Minor mismatch follows candidate compatibility_level unless override permits | FULLY | — |
| VCE-03 | Patch mismatch follows candidate compatibility_level unless override permits | FULLY | — |
| VCE-04 | Removed stage always rejects | FULLY | — |
| VCE-05 | Hard deprecation rejects unless override present | FULLY | — |
| VCE-06 | Soft deprecation emits warning, remains compatible by default | FULLY | — |
| VCE-07 | Equal inputs produce equal outputs | FULLY | — |
| VCE-08 | Rejection reason deterministic | FULLY | — |
| VCE-09 | Warnings deterministic | FULLY | — |
| VCE-10 | No non-deterministic side effects | FULLY | — |
| VCE-11 | Override use sets `override_applied=True` in output | **MISSING** | **SPEC_AHEAD** (real gap) |

**VCI/VCE compliance: 35/36 FULLY (97%).** **VCE-11 is a real gap**: `compatibility_gate.py`
is **shadow-mode only** — it evaluates compatibility but does **not** implement the override
contract (`override_applied` is not set in output). This is a genuine implementation gap vs
the X.6.2 Contract spec (binding). Unlike the Draft-spec PARTIAL items, this is a binding
Contract invariant that the code does not yet satisfy. Flagged for J.2 (ERROR) and J.3
(remediation).

### 2.13 Scena Runtime Pipeline — Creation/Ingestion/Materialization (`SC`) — 12 invariants

**Implementation surface:** `chorais/execution/evaluators/` (governance, security,
precedence, federation, compatibility, replay_sealing), `chorais/scena/registry.py`
(`ScenaRegistry`), `chorais/execution/discovery.py` (`RuntimeRegistryHubBuilder`).

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| SC-01 | `RegistryEntry` authoritative for HOT-tier scenas | FULLY | — |
| SC-02 | `metadata_extensions` must use canonical keys | FULLY | — |
| SC-03 | `capabilities_contract` must be attached and validated | FULLY | — |
| SC-04 | All ingestion paths deterministic and replay-safe | FULLY | — |
| SC-05 | Diagnostics emitted through canonical boundary diagnostic surfaces | FULLY | — |
| SC-06 | Duplicate run_id ingestion → materialization forbidden, fail via precedence check | FULLY | — |
| SC-07 | Security posture denies source trust → materialization forbidden, fail | FULLY | — |
| SC-08 | Purged retention outcome → no materialization, tombstoned/archival evidence only, no promotion | FULLY | — |
| SC-09 | Newly created runtime scena → HOT materialization, no WARM/COLD | FULLY | — |
| SC-10 | Non-hot candidate by policy → WARM storage, promotion via `promote_scena` | FULLY | — |
| SC-11 | Archived retention candidate → WARM/COLD per archival policy, promotion via `promote_scena` | FULLY | — |
| SC-12 | Immediate execution inspection → HOT materialization | FULLY | — |

**SC compliance: 12/12 FULLY (100%).** SC-06 (duplicate run_id) is enforced by the
`PrecedenceEvaluator`; SC-07 by the `SecurityEvaluator`; SC-08 by the governance
`retention_policy` (X7G41 purge-blocked); SC-09…SC-12 by the materialization contract in
`_build_scena_metadata_extensions` and the evaluator pipeline invocation contexts.

### 2.14 Restart / Lowering Semantics (`RL`) and Chord Lowering Contract (`LC`) — 32 invariants

**Implementation surface:** `chorais/runtime/replay_harness.py` (restart/lowering lifecycle),
`chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chord/ir/validator.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| RL-01 | Each replayed restart invokes `restart_from_stasis(...)` | FULLY | — |
| RL-02 | Identity and permission epochs re-applied deterministically | FULLY | — |
| RL-03 | Restart replay emits deterministic `RestartEvent` entries | FULLY | — |
| RL-04 | Authorization-level changes derived from replay diagnostics (`RESTART_AUTHORIZATION_LEVEL_CHANGED`) | FULLY | — |
| RL-05 | Lowering applied through `evaluate_scena_lowering(...)` | FULLY | — |
| RL-06 | Lowered governance envelope deterministic and derived from prior envelope | FULLY | — |
| RL-07 | Replay emits deterministic `LoweringEvent` entries | FULLY | — |
| RL-08 | Permission-drift replay sets deterministic drift preconditions before restart handling | FULLY | — |
| RL-09 | Replay reproduces drift outcomes through restart/lowering governance paths | FULLY | — |
| RL-10 | Mismatched drift outcomes surfaced through governance and operational mismatches | FULLY | — |
| RL-11 | Restart-chain equivalence compares count, ordering, payload, authorization flag | FULLY | — |
| RL-12 | Lowering-chain equivalence compares count, ordering, transition levels | FULLY | — |
| RL-13 | Restart/lowering timing/ordering mismatches → `OPERATIONAL_SEQUENCE` | FULLY | — |
| RL-14 | Restart/lowering decision mismatches → `GOVERNANCE_DECISION` | FULLY | — |
| RL-15 | Canon confidence degrades via replay-equivalence mismatch factors for lifecycle divergences | FULLY | — |
| LC-01 | No lowering-stage reorder in X.M.3 | FULLY | — |
| LC-02 | No implicit coercion changes across stage boundaries | FULLY | — |
| LC-03 | No runtime context nondeterminism introduction | FULLY | — |
| LC-04 | Deterministic scena stage graph construction | FULLY | — |
| LC-05 | Deterministic stage copy and argument key ordering | FULLY | — |
| LC-06 | Deterministic stage/invocation/transition ordering | FULLY | — |
| LC-07 | Deterministic pass execution | FULLY | — |
| LC-08 | Error accumulation and deterministic sorting | FULLY | — |
| LC-09 | Deterministic expansion pass pipeline | FULLY | — |
| LC-10 | Deterministic ordering via stage/transition index maps | FULLY | — |
| LC-11 | Canonical ordering policy | FULLY | — |
| LC-12 | Canonical metadata/trace/error normalization | FULLY | — |
| LC-13 | Hash generation | FULLY | — |
| LC-14 | Deterministic stage/transition graph projection | FULLY | — |
| LC-15 | Deterministic initial stage resolution | FULLY | — |
| LC-16 | Deterministic provider/tool/memory registry extraction | FULLY | — |
| LC-17 | No nondeterministic runtime fields in canonical outputs | FULLY | — |

**RL/LC compliance: 32/32 FULLY (100%).**

### 2.15 Operational Simulation (`OS`) and Provider Simulation (`PS`) — 17 invariants

**Implementation surface:** `chorais/runtime/operational_simulation.py`,
`provider_simulation.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| OS-01 | `replay_scena` uses `OperationalSimulator` as only retry/backoff/stasis source | FULLY | — |
| OS-02 | Replay provenance operational chain sourced from simulator-recorded events | FULLY | — |
| OS-03 | Retry delays from `RetrySchedule.intervals_ms` up to `attempts`; `None` when exhausted | FULLY | — |
| OS-04 | Backoff delays from `BackoffSchedule.intervals_ms`; `None` when exhausted | FULLY | — |
| OS-05 | Recording `stasis_exit` advances to next stasis window | FULLY | — |
| OS-06 | Stasis enter/exit events use stasis-window canonical timestamps | FULLY | — |
| OS-07 | Other events use deterministic logical timestamps from a fixed epoch | FULLY | — |
| OS-08 | `record_operational_event(...)` appends deterministic events to simulator-owned `OperationalEventChain` | FULLY | — |
| PS-01 | Duplicate `at_attempt` mappings rejected during simulator init | FULLY | — |
| PS-02 | Missing `at_attempt` mapping raises `ProviderSimulationMissingAttemptError` | FULLY | — |
| PS-03 | No fallback to real providers in replay | FULLY | — |
| PS-04 | `success` → provider call succeeds, replay proceeds | FULLY | — |
| PS-05 | `transient_failure` → provider outage semantics, drives retry/backoff/stasis | FULLY | — |
| PS-06 | `rate_limit` → retryable provider pressure, drives retry/backoff/stasis | FULLY | — |
| PS-07 | `permanent_failure` → deterministic escalation, replay outcome failed | FULLY | — |
| PS-08 | Every simulated attempt appends deterministic `ProviderSelectionEvent` reason `replay_simulated_outcome:<outcome>` | FULLY | — |
| PS-09 | Provider events captured in replay provenance `ProviderSelectionChain` | FULLY | — |

**OS/PS compliance: 17/17 FULLY (100%).**

### 2.16 Persona Grammar (`PB` / `PCP` / `PR` / `PP`) — 43 invariants

**Implementation surface:** `chorais/x10/personas/` (`schema.py`, `registry.py`,
`adapter_interface.py`, `adapters.py`, `bundles/`), `chorais/runtime/persona_executor.py`,
`persona_gate_v2.py`, `governance_profile_resolver.py`, `governance_profile_introspector.py`,
`chord/ir/effective_builder.py`.

| ID | Implementation | Status | Drift Direction |
|---|---|---|---|
| PB-01 | Persona bundles stored under `chorais/x10/personas/bundles/` | FULLY | — |
| PB-02 | `persona.json` includes Identity: `persona_id`, `description`, `version` | FULLY | — |
| PB-03 | Metadata section (authorship and tags) required | FULLY | — |
| PB-04 | Capabilities section (decision styles, tool affinities, interaction modes) required | FULLY | — |
| PB-05 | Governance compatibility section (supported envelopes) required | FULLY | — |
| PB-06 | Provider compatibility section (supported providers) required | FULLY | — |
| PB-07 | Adapter reference optional | FULLY | — |
| PB-08 | Structural metadata validity enforced | FULLY | — |
| PB-09 | Non-empty capability declarations | FULLY | — |
| PB-10 | Governance compatibility declarations enforced on load | FULLY | — |
| PB-11 | Provider compatibility declarations enforced on load | FULLY | — |
| PB-12 | Valid optional adapter references | FULLY | — |
| PCP-01 | `decision_styles`: non-empty list | FULLY | — |
| PCP-02 | `tool_affinities`: non-empty list | FULLY | — |
| PCP-03 | `interaction_modes`: non-empty list | FULLY | — |
| PCP-04 | `metadata`: deterministic capability metadata map | FULLY | — |
| PCP-05 | `governance_compatibility.supported_envelopes`: non-empty | FULLY | — |
| PCP-06 | `provider_compatibility.supported_providers`: non-empty | FULLY | — |
| PCP-07 | Adapters may expose `invoke(prompt, context=None)` and `adapter_metadata()` | FULLY | — |
| PCP-08 | Canonical adapter interface at `chorais/x10/personas/adapter_interface.py` | FULLY | — |
| PR-01 | Each persona bundle declared by `*/persona.json` | FULLY | — |
| PR-02 | `schema_version` fixed string `x10.persona.v1` | FULLY | — |
| PR-03 | `persona_id` stable unique identifier | FULLY | — |
| PR-04 | `metadata` deterministic metadata map | FULLY | — |
| PR-05 | `adapter` optional execution adapter reference | FULLY | — |
| PR-06 | Deterministic discovery by sorted metadata file paths | FULLY | — |
| PR-07 | Deterministic loading by sorted `persona_id` | FULLY | — |
| PR-08 | Deterministic capability projection from canonical metadata | FULLY | — |
| PR-09 | Deterministic selection by lexical tie-break ordering | FULLY | — |
| PR-10 | Adapter entrypoint format `module.path:AttributeName` | FULLY | — |
| PR-11 | Registry validation checks adapter exposes `invoke(prompt, context=None)` | FULLY | — |
| PR-12 | Registry validation checks adapter exposes `adapter_metadata()` | FULLY | — |
| PP-01 | Profile body may include `posture` and governance map blocks | FULLY | — |
| PP-02 | Governance entries carried as map values, normalized in effective IR | FULLY | — |
| PP-03 | Profile refs canonical `name@version` | FULLY | — |
| PP-04 | `requires`, `forbids`, `defaults` are per-governance-block maps | FULLY | — |
| PP-05 | `compatibility` validated as required key/value constraints | FULLY | — |
| PP-06 | Invalid block names/shapes are terminal validation errors | FULLY | — |
| PP-07 | No implicit coercion of non-map governance block values | FULLY | — |
| PP-08 | No silent ignore of unsupported posture block names | FULLY | — |
| PP-09 | No best-effort mode on requires/forbids violations | FULLY | — |
| PP-10 | No merge-order mutation across profile/posture/governance application | FULLY | — |
| PP-11 | Violations are blocking for effective IR construction | FULLY | — |

**PB/PCP/PR/PP compliance: 43/43 FULLY (100%).** The persona grammar is fully implemented
across the X.10.2 bundle/capability/registry surface and the X.M.3 profiles-and-postures
contract (via `governance_profile_resolver.py` and `effective_builder.py`).

---

## 3. Compliance Summary

### 3.1 Compliance Matrix (aggregate)

| Subsystem | Invariants | FULLY | PARTIAL | MISSING | DRIFTED | CONFLICTING | INTENT-LEVEL | Compliance % |
|---|---|---|---|---|---|---|---|---|
| RC (Replay Contract) | 51 | 51 | 0 | 0 | 0 | 0 | 0 | 100% |
| RG (Replay Goldens) | 12 | 11 | 1 | 0 | 0 | 0 | 0 | 92% |
| DDF (Drift Detection) | 40 | 22 | 18 | 0 | 0 | 0 | 0 | 55% |
| GRE (Governance Envelope) | 20 | 19 | 0 | 0 | 0 | 1 | 0 | 95% |
| RA (Runtime Admissibility) | 25 | 24 | 1 | 0 | 0 | 0 | 0 | 96% |
| SE (Stability Envelope) | 15 | 9 | 6 | 0 | 0 | 0 | 0 | 60% |
| RCE (Runtime Ceilings) | 20 | 19 | 1 | 0 | 0 | 0 | 0 | 95% |
| PC (Provenance Chain) | 21 | 21 | 0 | 0 | 0 | 0 | 0 | 100% |
| CC (Canon Confidence) | 13 | 11 | 0 | 0 | 2 | 0 | 0 | 85% |
| GP (Governance Provenance) | 18 | 0 | 0 | 0 | 0 | 0 | 18 | n/a (INTENT) |
| DC (Distributed Consistency) | 39 | 28 | 11 | 0 | 0 | 0 | 0 | 72% |
| VCI/VCE (Schema Compat) | 36 | 35 | 0 | 1 | 0 | 0 | 0 | 97% |
| SC (Scena Pipeline) | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 100% |
| RL/LC (Restart/Lowering) | 32 | 32 | 0 | 0 | 0 | 0 | 0 | 100% |
| OS/PS (Simulation) | 17 | 17 | 0 | 0 | 0 | 0 | 0 | 100% |
| PB/PCP/PR/PP (Persona) | 43 | 43 | 0 | 0 | 0 | 0 | 0 | 100% |
| **Total (runtime-mappable)** | **396** | **334** | **38** | **1** | **2** | **1** | **18** | **84%** |

**Notes on the aggregate:**
- 396 runtime-mappable invariants (414 total − 18 INTENT-LEVEL GP).
- 334 FULLY, 38 PARTIAL, 1 MISSING (VCE-11), 2 DRIFTED (CC-12/CC-13), 1 CONFLICTING
  (GRE-01).
- **84% overall runtime compliance.** The PARTIAL items are overwhelmingly (36/38)
  cluster-wide/distributed invariants in **Draft (Pre-Release)** specs (DDF, SE, DC) that
  are aspirational (SPEC_AHEAD) — expected, not code failures.
- The **2 genuine code gaps** are: **VCE-11** (MISSING — override contract not implemented
  in shadow-mode `compatibility_gate.py`) and **RA-24** (PARTIAL — wall-clock audit
  timestamps, a determinism nuance).
- The **2 DRIFTED** items (CC-12/CC-13) and **1 CONFLICTING** (GRE-01) are **spec
  problems**, not code problems — the code is authoritative and the specs need updating
  (J.3).

### 3.2 Compliance Score by Subsystem (chart)

| Subsystem | Score |
|---|---|
| RC, PC, SC, RL/LC, OS/PS, Persona | 100% |
| VCI/VCE | 97% |
| RA | 96% |
| GRE, RCE | 95% |
| RG | 92% |
| CC | 85% |
| DC | 72% |
| SE | 60% |
| DDF | 55% |

---

## 4. Implementation Drift Ledger

Every invariant that is not FULLY is listed with its drift direction and disposition.

| ID | Status | Drift Direction | Disposition |
|---|---|---|---|
| RG-08 | PARTIAL | SPEC_AHEAD | CI matrix item; not a code defect. Verify multi-Python CI in J.3. |
| DDF-01,03,04,05,08,09,10,12,16,22,24,25,28,29,31,33,38,40 | PARTIAL | SPEC_AHEAD | Draft spec; cluster-wide enforcement aspirational. Track for Batch L (Distributed Runtime). |
| GRE-01 | CONFLICTING | J0-D-06 | Spec contradiction; resolve in J.3 (code-authoritative: derive `execution_id` from deterministic inputs only). |
| RA-24 | PARTIAL | SPEC_OUTDATED (nuance) | Wall-clock audit timestamps; replay harness normalizes. Determinism nuance, not spec violation. Confirm in J.2. |
| SE-02,04,06,07,08,09,15 | PARTIAL | SPEC_AHEAD | Draft spec; distributed envelope propagation aspirational. Track for Batch L. |
| RCE-18 | PARTIAL | SPEC_AHEAD | Conditional resume path (OPTIONAL semantics) not exercised. |
| CC-12 | DRIFTED | **SPEC_OUTDATED** | Code does NOT implement `+0.05` simulation boost. **Spec must be updated** (remove boost). |
| CC-13 | DRIFTED | **SPEC_OUTDATED** | Code implements `simulation_fallback_used` as degradation. Spec's dual treatment is contradictory; code is authoritative. |
| DC-02,04,06,08,09,10,13,16,20,21,27,39 | PARTIAL | SPEC_AHEAD | Draft spec; cluster-wide convergence/SLO aspirational. Track for Batch L. |
| VCE-11 | **MISSING** | **SPEC_AHEAD (real gap)** | `compatibility_gate.py` is shadow-mode only; `override_applied` not implemented. **Genuine code gap** vs binding X.6.2 Contract. Remediate in J.3. |
| GP-01…GP-18 | INTENT-LEVEL | — | X.8.5 intent-level; not runtime-implementable. Excluded from runtime score. |

### Drift-Direction Tally

| Direction | Count | Meaning |
|---|---|---|
| SPEC_AHEAD (aspirational Draft spec; code behind) | 36 | Expected; code catch-up tracked for Batch L (and CI for RG-08). |
| SPEC_AHEAD (real code gap) | 1 | VCE-11 — must be remediated in code. |
| SPEC_OUTDATED (code newer; spec must update) | 2 | CC-12, CC-13 (plus the J0-D-11 chain-taxonomy spec update). |
| CONFLICTING (spec contradiction) | 1 | GRE-01 (J0-D-06). |
| INTENT-LEVEL | 18 | GP-01…GP-18. |
| Determinism nuance | 1 | RA-24. |

**Key conclusion:** The codebase is **ahead of the specs** in the areas that matter most
(replay, provenance, canon-confidence, admissibility, ceilings, scena pipeline, restart/
lowering, simulation, persona grammar — all 100% or near-100%). The non-compliant items are
overwhelmingly **aspirational Draft-spec cluster invariants** (DDF/SE/DC) that belong to
**Batch L (Distributed Runtime)**, plus **one genuine code gap** (VCE-11) and **three spec
problems** (CC-12/CC-13, GRE-01) that must be fixed in J.3 by **updating the specs**, not
the code.

---

## 5. J.1 Gate

Phase J.1 has produced:

- ✅ **Implementation Mapping Table** (§2, all 414 invariants mapped to implementation).
- ✅ **Compliance Matrix** (spec invariant vs implementation status, §3.1).
- ✅ **Implementation Drift Ledger** (§4, with drift direction per user directive).
- ✅ **Per-subsystem Compliance Score** (§3.2).

**Gate: PASS.** Batch J may proceed to **Phase J.2 — Drift Detection & Drift Ledger**.

### Handoff to J.2

J.2 will apply the Drift Detection Framework categories (Schema/Routing/Certification/
Provenance/Fastlane/Distributed-Consistency/Stability-Envelope drift) to the findings above,
classify severity (INFO/WARN/ERROR/CRITICAL), and produce the Governance/Replay/Spec drift
ledgers. The confirmed code-authoritative findings (CC-12/CC-13 spec-outdated, GRE-01
conflicting, VCE-11 real gap) will be carried forward with severity classification.
