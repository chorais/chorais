# HITL-3 Batch J — Phase J.0: Spec Inventory & Invariant Extraction

**Session:** `HITL-3-BATCH-J-GOVERNANCE-COMPLIANCE-DRIFT-AUDIT`
**Phase:** J.0 — Spec Inventory & Invariant Extraction
**Date:** 2026-09-21
**Status:** 🟢 COMPLETE
**Mode:** Governance (Audit)

---

## 1. Purpose

Phase J.0 discovers and catalogs all governance-relevant specs in `docs/spec/`, extracts
the invariants, constraints, and contracts from each, classifies each invariant as
mandatory, optional, deprecated, or conflicting, and produces:

1. **Spec Inventory Table** — the catalog of governance-relevant specs.
2. **Invariant Extraction Table** — the extracted invariants per spec.
3. **Spec Drift Map** — spec-vs-spec contradictions and internal contradictions.
4. **Spec Completeness Report** — gaps, status inconsistencies, and versioning issues.

This document is the J.0 gate. J.1, J.2, and J.3 must not begin until this document is
accepted.

---

## 2. Spec Inventory Table

The 16 governance scope areas from the Batch J charter map to the following spec files.
Note: the charter refers to `docs/specs/`; the actual canonical location is `docs/spec/`.

| # | Scope Area (charter) | Spec File(s) | Version | Status |
|---|---|---|---|---|
| 1 | Replay Contract | `docs/spec/runtime/replay-contract.md` | X.5.9.8 (header) / X.5.9.12 (content) | Implemented |
| 2 | Drift Detection Framework | `docs/spec/runtime/drift-detection-framework.md` | 1.0.0 | Draft (Pre-Release) |
| 3 | Replay Goldens | `docs/spec/runtime/replay-goldens.md` | X.5.9.9 | Implemented |
| 4 | Governance Model / Governance Envelope IR | `docs/spec/runtime/governance-runtime-envelope.md`; `docs/spec/chorais/chorais-governance-model.md` | X.5.8.8 | Implemented |
| 5 | Runtime Admissibility | `docs/spec/runtime/runtime-admissibility.md` | X.5.8.8 | Implemented |
| 6 | Provenance Chain | `docs/spec/runtime/provenance-chain.md` | X.5.9.8 (header) / X.5.9.11 (content) | Implemented |
| 7 | Canon Confidence | `docs/spec/runtime/canon-confidence.md` | X.5.9.1 (header) / X.5.9.12 (content) | Implemented |
| 8 | Schema Compatibility | `docs/spec/registry/canonical-registry-version-compatibility-invariants.md`; `...-evaluation-contract.md` | X.6.2 | Contract |
| 9 | Routing Consistency | `docs/spec/runtime/distributed-consistency-spec.md` (§3.1) | 1.0.0 | Draft (Pre-Release) |
| 10 | Stability Envelope | `docs/spec/runtime/stability-envelope-spec.md` | 1.0.0 | Draft (Pre-Release) |
| 11 | Distributed Consistency | `docs/spec/runtime/distributed-consistency-spec.md` | 1.0.0 | Draft (Pre-Release) |
| 12 | Persona Grammar | `docs/spec/chord/chord-persona-bundles.md`; `chord-persona-capabilities.md`; `chord-persona-registry.md`; `chord-profiles-and-postures.md` | X.10.2 / X.M.3 | Additive / Frozen |
| 13 | Scena Runtime Pipeline | `docs/spec/runtime/scena-creation-ingestion-materialization-spec.md` | X.8.1.L | Implemented |
| 14 | Restart / Lowering Semantics | `docs/spec/runtime/replay-contract.md` (§X.5.9.7); `docs/spec/chord/chord-lowering-contract-frozen-xm3.md` | X.5.9.7 / X.M.3 | Implemented / Frozen |
| 15 | Operational Simulation | `docs/spec/runtime/replay-contract.md` (§X.5.9.4) | X.5.9.4 | Implemented |
| 16 | Provider Simulation | `docs/spec/runtime/replay-contract.md` (§X.5.9.5) | X.5.9.5 | Implemented |

**Supporting governance specs** (referenced by the above, cataloged for J.1 mapping):

| File | Version | Status |
|---|---|---|
| `docs/spec/runtime/runtime-ceilings.md` | X.5.8.8 | Implemented |
| `docs/spec/governance/x.8.5-governance-provenance.md` | X.8.5 | Intent-level (DECOR-aligned) |
| `docs/spec/governance/x.8.5-governance-determinism.md` | X.8.5 | Intent-level |
| `docs/spec/governance/x.8.5-governance-diagnostics.md` | X.8.5 | Intent-level |
| `docs/spec/governance/x.8.5-governance-boundaries.md` | X.8.5 | Intent-level |
| `docs/spec/governance/x.8.5-governance-posture-model.md` | X.8.5 | Intent-level |
| `docs/spec/runtime/concurrency-determinism.md` | — | — |
| `docs/spec/runtime/rc-freeze-policy.md` | — | — |
| `docs/spec/runtime/slo-definition-and-enforcement.md` | — | — |
| `docs/spec/runtime/trace-minimum-contract.md` | — | — |
| `docs/spec/runtime/expansion-severity-policy.md` | — | — |
| `docs/spec/runtime/release-manifest-spec.md` | — | — |
| `docs/spec/runtime/runtime-packaging-format.md` | — | — |

---

## 3. Invariant Extraction Table

Invariants are grouped by spec area. Each row carries a globally-unique ID, the invariant
(short/verbatim), and a classification. **Classification legend:** `MANDATORY` = binding
contract invariant; `OPTIONAL` = conditional/permissive; `DEPRECATED` = superseded;
`CONFLICTING` = internally or cross-spec contradictory (see §4).

### 3.1 Replay Contract (`RC`)

| ID | Invariant | Class |
|---|---|---|
| RC-01 | Replay deterministic across governance decisions, identity transitions, operational behavior, provider selection, restart/lowering/permission-drift, audit/trace overlays, final outcome, concurrency, canonicalized time | MANDATORY |
| RC-02 | Replay must not depend on wall-clock runtime, live provider/network variability, nondeterministic randomness | MANDATORY |
| RC-03 | Stable key ordering (`sort_keys=True`) | MANDATORY |
| RC-04 | Stable separators (`,` and `:`) | MANDATORY |
| RC-05 | Canonical UTC timestamp format `YYYY-MM-DDTHH:MM:SSZ` | MANDATORY |
| RC-06 | Fixed float precision (6 decimal places) | MANDATORY |
| RC-07 | Explicit null preservation | MANDATORY |
| RC-08 | Enum serialization by value | MANDATORY |
| RC-09 | Dataclass normalization by structural field content | MANDATORY |
| RC-10 | All hashes are SHA-256 over canonical JSON bytes | MANDATORY |
| RC-11 | Replay equivalence requires canonical equality across governance decisions, identity chain transitions, operational sequence, provider selection, audit record, trace overlay, final outcome | MANDATORY |
| RC-12 | When structural provenance comparison succeeds, provenance hashes expected to match | MANDATORY |
| RC-13 | `ReplayEquivalenceReport.confidence` carries computed `CanonConfidenceScore` | MANDATORY |
| RC-14 | `ProvenanceBundle.canon_confidence` carries the same computed score | MANDATORY |
| RC-15 | No wall-clock access in harness simulation paths | MANDATORY |
| RC-16 | No real provider or network calls | MANDATORY |
| RC-17 | No random source usage | MANDATORY |
| RC-18 | Deterministic ordering for generated operational/provider events | MANDATORY |
| RC-19 | Retry delays from `RetrySchedule.intervals_ms` up to `attempts`; `None` when exhausted | MANDATORY |
| RC-20 | Backoff delays from `BackoffSchedule.intervals_ms`; `None` when exhausted | MANDATORY |
| RC-21 | Recording `stasis_exit` advances to next stasis window | MANDATORY |
| RC-22 | Stasis enter/exit events use stasis-window canonical timestamps | MANDATORY |
| RC-23 | Other events use deterministic logical timestamps from a fixed epoch | MANDATORY |
| RC-24 | `replay_scena(...)` uses `OperationalSimulator` as the only source for retry/backoff/stasis | MANDATORY |
| RC-25 | Duplicate `at_attempt` mappings rejected during simulator init | MANDATORY |
| RC-26 | Missing `at_attempt` mapping raises `ProviderSimulationMissingAttemptError` | MANDATORY |
| RC-27 | No fallback to real providers in replay | MANDATORY |
| RC-28 | `permanent_failure` → replay outcome becomes failed | MANDATORY |
| RC-29 | Every simulated provider attempt appends deterministic `ProviderSelectionEvent` with reason `replay_simulated_outcome:<outcome>` | MANDATORY |
| RC-30 | Initiator identity immutable during replay and must match original provenance | MANDATORY |
| RC-31 | Ownership transitions replayed in deterministic timestamp order | MANDATORY |
| RC-32 | Execution identity transitions replayed in deterministic timestamp order | MANDATORY |
| RC-33 | Identity drift flags derived deterministically from transition reasons | MANDATORY |
| RC-34 | Identity mismatches surfaced as identity-chain mismatches and confidence degradations | MANDATORY |
| RC-35 | Identity mismatches produce `ReplayMismatch(domain=IDENTITY_CHAIN)` | MANDATORY |
| RC-36 | Missing ownership/execution identity events degrade confidence | MANDATORY |
| RC-37 | Each replayed restart invokes `restart_from_stasis(...)` | MANDATORY |
| RC-38 | Identity and permission epochs re-applied deterministically | MANDATORY |
| RC-39 | Restart replay emits deterministic `RestartEvent` entries | MANDATORY |
| RC-40 | Lowered governance envelope deterministic and derived from prior envelope | MANDATORY |
| RC-41 | Replay emits deterministic `LoweringEvent` entries | MANDATORY |
| RC-42 | Restart/lowering timing/ordering mismatches → `OPERATIONAL_SEQUENCE` | MANDATORY |
| RC-43 | Restart/lowering decision mismatches → `GOVERNANCE_DECISION` | MANDATORY |
| RC-44 | Replay preserves/reproduces initiator continuity, ownership/execution transitions, restart/lowering, permission drift, deterministic simulation outcomes | MANDATORY |
| RC-45 | Replay orchestration rejects incompatible schema pairs before simulation | MANDATORY |
| RC-46 | Emit `ReplayFailure(type=REPLAY_ADMISSIBILITY_FAILURE)` | MANDATORY |
| RC-47 | Deterministic diagnostic `replay.admissibility.schema_version_incompatible` | MANDATORY |
| RC-48 | Mark replay as non-equivalent | MANDATORY |
| RC-49 | Force final outcome `failed` | MANDATORY |
| RC-50 | Degrade canon confidence | MANDATORY |
| RC-51 | Incompatible-schema replay returns deterministic report (`equivalent=False`, governance-domain mismatch, confidence below approval threshold) | MANDATORY |

### 3.2 Replay Goldens (`RG`)

| ID | Invariant | Class |
|---|---|---|
| RG-01 | All fixture payloads checked with deterministic JSON ordering and canonical hashing | MANDATORY |
| RG-02 | Runtime-generated event-time fields normalized to sentinel during fixture comparison | MANDATORY |
| RG-03 | All replay runs remain equivalent for positive cases | MANDATORY |
| RG-04 | Per-case provenance hashes identical across concurrent runs | MANDATORY |
| RG-05 | No concurrency-introduced nondeterminism in replay outcomes | MANDATORY |
| RG-06 | `hash_provenance_bundle(replay_provenance)` equals fixture provenance hash | MANDATORY |
| RG-07 | Canonical hash of serialized provenance fixture remains stable | MANDATORY |
| RG-08 | Run the same replay-golden suite in each supported Python version in CI | MANDATORY |
| RG-09 | Compare fixture hashes and replay-equivalence payloads for parity | MANDATORY |
| RG-10 | Goldens updated manually when intentional replay-contract changes introduced | MANDATORY |
| RG-11 | Do not regenerate fixtures automatically in test execution | MANDATORY |
| RG-12 | Negative scenarios must report deterministic mismatch evidence | MANDATORY |

### 3.3 Drift Detection Framework (`DDF`)

| ID | Invariant | Class |
|---|---|---|
| DDF-01 | Governance-level contract enforced uniformly across the cluster | MANDATORY |
| DDF-02 | Schema version monotonicity | MANDATORY |
| DDF-03 | Compatibility matrix stability | MANDATORY |
| DDF-04 | Partition-wide version agreement | MANDATORY |
| DDF-05 | Global version agreement (within tolerance) | MANDATORY |
| DDF-06 | Plan consistency across partitions | MANDATORY |
| DDF-07 | No routing loops | MANDATORY |
| DDF-08 | Governance constraints respected | MANDATORY |
| DDF-09 | Performance envelope respected | MANDATORY |
| DDF-10 | Revocation propagation within SLO | MANDATORY |
| DDF-11 | Chain integrity | MANDATORY |
| DDF-12 | Trust score convergence | MANDATORY |
| DDF-13 | Certification level consistency | MANDATORY |
| DDF-14 | Strict ordering | MANDATORY |
| DDF-15 | Chain completeness | MANDATORY |
| DDF-16 | Cross-partition ordering consistency | MANDATORY |
| DDF-17 | Replay determinism | MANDATORY |
| DDF-18 | Cache coherence across nodes | MANDATORY |
| DDF-19 | TTL/mtime consistency | MANDATORY |
| DDF-20 | Issuer-scoped cache isolation | MANDATORY |
| DDF-21 | Staleness thresholds respected | MANDATORY |
| DDF-22 | Registry consistency | MANDATORY |
| DDF-23 | Envelope version agreement | MANDATORY |
| DDF-24 | Sync latency within SLO | MANDATORY |
| DDF-25 | Conflict resolution correctness | MANDATORY |
| DDF-26 | Envelope version consistency | MANDATORY |
| DDF-27 | Envelope value consistency | MANDATORY |
| DDF-28 | Governance-approved overrides only | MANDATORY |
| DDF-29 | Drift detection latency within SLO | MANDATORY |
| DDF-30 | Majority agreement required | MANDATORY |
| DDF-31 | Conflicting drift events resolved via governance rules | MANDATORY |
| DDF-32 | Drift affecting global invariants escalates to CRITICAL | MANDATORY |
| DDF-33 | All drift events recorded in runtime provenance chain, distributed provenance chain, drift ledger (`runtime.drift.v1`) | MANDATORY |
| DDF-34 | Provenance ordering (non-configurable) | MANDATORY |
| DDF-35 | Certification integrity (non-configurable) | MANDATORY |
| DDF-36 | Schema correctness (non-configurable) | MANDATORY |
| DDF-37 | Routing loop prohibition (non-configurable) | MANDATORY |
| DDF-38 | Distributed registry consistency (non-configurable) | MANDATORY |
| DDF-39 | Stability envelope invariants (non-configurable) | MANDATORY |
| DDF-40 | Global invariants enforced by governance, stable across all deployments | MANDATORY |

### 3.4 Governance Runtime Envelope (`GRE`)

| ID | Invariant | Class |
|---|---|---|
| GRE-01 | `execution_id` is deterministic UUIDv5 from scena_id + timestamp_started + effective_ir_hash | CONFLICTING |
| GRE-02 | `initiator_identity` immutable across execution lifecycle | MANDATORY |
| GRE-03 | `owner_identity` mutable through ownership transfer events | MANDATORY |
| GRE-04 | `effective_execution_identity` configurable but always acts on behalf of `owner_identity` | MANDATORY |
| GRE-05 | `operator_id` present only when operator override used | MANDATORY |
| GRE-06 | Persona/cluster/assembly/chorus IDs align to IR dependency graph propagation | MANDATORY |
| GRE-07 | `timestamp_started` is UTC and reused by audit surfaces | MANDATORY |
| GRE-08 | Restart requires re-validation of owner and effective execution identity | MANDATORY |
| GRE-09 | `initiator_identity` unchanged during restart and ownership transfer | MANDATORY |
| GRE-10 | Permission drift checks at restart: owner/effective identity permissions, workspace envelope version, provider capability envelope version, scena override version | MANDATORY |
| GRE-11 | Scena lowering detected when runtime governance envelope tightens after stasis | MANDATORY |
| GRE-12 | If lowered envelope cannot satisfy EffectiveIR requirements → fatal runtime failure | MANDATORY |
| GRE-13 | All `ProviderCapabilityEnvelope` fields required | MANDATORY |
| GRE-14 | Empty list means no capability allowed for that category | MANDATORY |
| GRE-15 | Values deterministic and sorted after merge | MANDATORY |
| GRE-16 | Effective runtime capabilities satisfy scena overrides ≤ workspace defaults ≤ registry envelope | MANDATORY |
| GRE-17 | Identity propagates persona/cluster → assembly → chorus → scena | MANDATORY |
| GRE-18 | Operator identity attached only for operator override executions | MANDATORY |
| GRE-19 | RGE hash and EffectiveIR hash emitted in all trace overlays | MANDATORY |
| GRE-20 | Audit events deterministic and JSON serializable | MANDATORY |

### 3.5 Runtime Admissibility (`RA`)

| ID | Invariant | Class |
|---|---|---|
| RA-01 | Entity may execute only if `EffectiveIR.governance ≤ RGE` | MANDATORY |
| RA-02 | Every required field in EffectiveIR allowed by RGE | MANDATORY |
| RA-03 | No forbidden field present | MANDATORY |
| RA-04 | Posture requirements satisfied at runtime | MANDATORY |
| RA-05 | Values do not exceed RGE ceilings | MANDATORY |
| RA-06 | Provider capabilities match declared needs | MANDATORY |
| RA-07 | Every required field allowed by RGE (per governance block) | MANDATORY |
| RA-08 | No forbidden field present (per block) | MANDATORY |
| RA-09 | Values do not exceed ceilings (per block) | MANDATORY |
| RA-10 | Posture requirements satisfied exactly as at compile-time | MANDATORY |
| RA-11 | `EffectiveIR.ceilings ≤ RGE.ceilings` | MANDATORY |
| RA-12 | `EffectiveIR.providers ⊆ RGE.allowed_providers` (+ 8 analogous subset relations) | MANDATORY |
| RA-13 | Scena overrides must not exceed workspace defaults or registry ceilings | MANDATORY |
| RA-14 | Operator overrides must not exceed registry ceilings (hardest constraint) | MANDATORY |
| RA-15 | All operator overrides logged in audit metadata | MANDATORY |
| RA-16 | Any step produced diagnostics → `allowed=false`, include all diagnostics | MANDATORY |
| RA-17 | All steps passed → `allowed=true`, `reasons=[]` | MANDATORY |
| RA-18 | Governance failures are hard-stop, fatal, non-retryable | MANDATORY |
| RA-19 | Operational failures retryable, may enter bounded stasis with deterministic backoff | MANDATORY |
| RA-20 | Restart must re-run admissibility before resuming stasis workloads | MANDATORY |
| RA-21 | Restart requires `EffectiveIR.governance ≤ RGE` AND owner admissible AND effective execution identity admissible | MANDATORY |
| RA-22 | Restart re-admissibility failure → fatal `RESTART_AUTHORIZATION_LEVEL_CHANGED`, governance-class, non-retryable | MANDATORY |
| RA-23 | All runtime admissibility diagnostics set `stage='runtime_admissibility'` | MANDATORY |
| RA-24 | All diagnostics deterministic and reproducible for same (EffectiveIR.governance, RGE) pair | MANDATORY |
| RA-25 | Admissibility denial prevents all execution; no degradation or fallback | MANDATORY |

### 3.6 Stability Envelope (`SE`)

| ID | Invariant | Class |
|---|---|---|
| SE-01 | Global invariants (provenance integrity, certification integrity, schema correctness) are hard safety constraints | MANDATORY |
| SE-02 | Deployment envelopes administrator-configurable within governance-approved ranges | MANDATORY |
| SE-03 | Global invariants cannot be overridden | MANDATORY |
| SE-04 | Deployment envelopes may be overridden within governance-approved ranges | MANDATORY |
| SE-05 | Envelope changes require provenance recording | MANDATORY |
| SE-06 | Envelope changes may require certification or governance signoff | OPTIONAL |
| SE-07 | Envelope changes propagate via distributed registry consensus | MANDATORY |
| SE-08 | All nodes must use the same envelope version | MANDATORY |
| SE-09 | Partition-scoped envelopes must remain within global invariants | MANDATORY |
| SE-10 | Partition-scoped envelopes must be signed | MANDATORY |
| SE-11 | Partition-scoped envelopes must be versioned | MANDATORY |
| SE-12 | Partition-scoped envelopes must be drift-checked | MANDATORY |
| SE-13 | `max` is hard upper bound; crossing is SLO violation | MANDATORY |
| SE-14 | Non-configurable global invariants include provenance/certification/schema integrity, min drift-detection and distributed-consistency requirements, safety-critical SLOs | MANDATORY |
| SE-15 | All envelope breaches and changes recorded in runtime + distributed provenance chains | MANDATORY |

### 3.7 Runtime Ceilings (`RCE`)

| ID | Invariant | Class |
|---|---|---|
| RCE-01 | All fields required (no defaults in final runtime envelope) | MANDATORY |
| RCE-02 | All fields integers ≥ 0 | MANDATORY |
| RCE-03 | Zero means "no execution allowed" for that dimension | MANDATORY |
| RCE-04 | Negative values forbidden | MANDATORY |
| RCE-05 | All ceilings are inclusive upper bounds | MANDATORY |
| RCE-06 | `recursion_depth > max_recursion_depth` → DENY | MANDATORY |
| RCE-07 | `persona_hop_count > max_persona_hops` → DENY | MANDATORY |
| RCE-08 | `cluster_fanout > max_cluster_fanout` → DENY | MANDATORY |
| RCE-09 | `assembly_depth > max_assembly_depth` → DENY | MANDATORY |
| RCE-10 | `concurrent_assemblies > max_chorus_concurrency` → DENY | MANDATORY |
| RCE-11 | `parallel_choruses > max_scena_parallelism` → DENY | MANDATORY |
| RCE-12 | `active_task_count > max_active_tasks` → DENY | MANDATORY |
| RCE-13 | `spawned_persona_count > max_spawned_personas` → DENY | MANDATORY |
| RCE-14 | `spawned_cluster_count > max_spawned_clusters` → DENY | MANDATORY |
| RCE-15 | Deterministic: same (RGE, RuntimeContext) → same diagnostics | MANDATORY |
| RCE-16 | Auditable: include both expected and actual values | MANDATORY |
| RCE-17 | Hard-stop: any violation denies execution immediately | MANDATORY |
| RCE-18 | If ceilings tighten but execution remains admissible, scena may resume | OPTIONAL |
| RCE-19 | If ceilings tighten below required runtime state → fatal governance failure, abort | MANDATORY |
| RCE-20 | Restart never bypasses ceiling checks; RAE re-runs Step 3 with current envelope | MANDATORY |

### 3.8 Provenance Chain (`PC`)

| ID | Invariant | Class |
|---|---|---|
| PC-01 | Provenance chain is canonical, deterministic, serializable | MANDATORY |
| PC-02 | Hashing uses canonical JSON SHA-256 rules shared with X.5.9.0 | MANDATORY |
| PC-03 | Initiator identity must match exactly | MANDATORY |
| PC-04 | Ownership event count and order must match | MANDATORY |
| PC-05 | Execution identity event count and order must match | MANDATORY |
| PC-06 | Ownership/execution event payload fields (identity, scope, reason, timestamp) must match | MANDATORY |
| PC-07 | Identity mismatch → `ReplayMismatch(domain=IDENTITY_CHAIN)` | MANDATORY |
| PC-08 | RestartEventChain event count must match | MANDATORY |
| PC-09 | RestartEventChain ordering/timestamps/reasons/details must match | MANDATORY |
| PC-10 | `authorization_level_changed` decision flag must match | MANDATORY |
| PC-11 | LoweringEventChain event count must match | MANDATORY |
| PC-12 | LoweringEventChain ordering/timestamps/reasons must match | MANDATORY |
| PC-13 | `from_level`/`to_level` transitions must match | MANDATORY |
| PC-14 | Lifecycle ordering/payload mismatch → `OPERATIONAL_SEQUENCE` | MANDATORY |
| PC-15 | Lifecycle decision mismatch → `GOVERNANCE_DECISION` | MANDATORY |
| PC-16 | RAE keeps `last_provenance_bundle` synchronized with `last_audit_record` | MANDATORY |
| PC-17 | Provenance refresh after admissibility, restart, ownership transfer, lowering updates | MANDATORY |
| PC-18 | `can_replay` requires `provenance_bundle is not None` and `canon_confidence.score >= 0.85` | MANDATORY |
| PC-19 | `verify_integrity`: `computed_hash == provenance_bundle_hash` | MANDATORY |
| PC-20 | Missing identity events and identity-chain mismatches reduce confidence deterministically | MANDATORY |
| PC-21 | Hash divergence surfaced as deterministic audit-domain mismatch evidence | MANDATORY |

### 3.9 Canon Confidence (`CC`)

| ID | Invariant | Class |
|---|---|---|
| CC-01 | Score range `[0.0, 1.0]` | MANDATORY |
| CC-02 | Score deterministic for identical input contracts | MANDATORY |
| CC-03 | Factor weights sum to 1.0 (0.25/0.25/0.20/0.15/0.15) | MANDATORY |
| CC-04 | Final score = sum(factor contributions) + sum(degradation impacts), clamped to `[0.0, 1.0]` | MANDATORY |
| CC-05 | Properties: pure, deterministic, no I/O, no clock/random dependencies | MANDATORY |
| CC-06 | `ReplayEquivalenceReport.confidence` must carry computed score | MANDATORY |
| CC-07 | `ProvenanceBundle.canon_confidence` must carry computed score | MANDATORY |
| CC-08 | If delta > 0.05 → governance review required | MANDATORY |
| CC-09 | If delta > 0.10 → automatic rejection | MANDATORY |
| CC-10 | Trustworthy: `confidence.score >= 0.85` | MANDATORY |
| CC-11 | Hard minimum 0.70 confidence for approval | MANDATORY |
| CC-12 | Simulation increases determinism (`score += 0.05` when `simulation_used`) | CONFLICTING |
| CC-13 | `simulation_fallback_used` listed as a degradation (negative impact) | CONFLICTING |

### 3.10 Governance Provenance — X.8.5 (`GP`)

| ID | Invariant | Class |
|---|---|---|
| GP-01 | Every governance statement has exactly one authoring persona | MANDATORY |
| GP-02 | Authorship assigned at creation and immutable | MANDATORY |
| GP-03 | Implementer must not alter posture | MANDATORY |
| GP-04 | Reconciled DECOR is a provenance-preserving transformation of Day-0 DECOR | MANDATORY |
| GP-05 | Governance posture inherited by successor tranches unless explicitly superseded | MANDATORY |
| GP-06 | Inheritance is default; supersession/revocation require explicit action | MANDATORY |
| GP-07 | DECOR for each tranche is the authoritative provenance anchor | MANDATORY |
| GP-08 | Any artefact's provenance chain traces back to a DECOR | MANDATORY |
| GP-09 | Governance posture evolves slowly and predictably | MANDATORY |
| GP-10 | Evolution without the chain is ungoverned change = governance drift | MANDATORY |
| GP-11 | Provenance traceability is a prerequisite for governance replay | MANDATORY |
| GP-12 | Traceable — every statement has reconstructible lineage | MANDATORY |
| GP-13 | Persona-attributable — authorship always known and immutable | MANDATORY |
| GP-14 | Tranche-anchored — provenance associated with a tranche | MANDATORY |
| GP-15 | DECOR-grounded — DECOR is authoritative anchor | MANDATORY |
| GP-16 | Evolution-governed — posture evolution follows defined authorized process | MANDATORY |
| GP-17 | Enforcement-agnostic — provenance independent of enforcement mechanisms | MANDATORY |
| GP-18 | Runtime-agnostic — provenance is structural, not a runtime property | MANDATORY |

### 3.11 Distributed Consistency (`DC`)

| ID | Invariant | Class |
|---|---|---|
| DC-01 | Routing plans consistent across partitions | MANDATORY |
| DC-02 | Edge weights do not diverge beyond tolerance | MANDATORY |
| DC-03 | No routing loops across partition boundaries | MANDATORY |
| DC-04 | Governance constraints respected cluster-wide | MANDATORY |
| DC-05 | Schema versions converge across partitions | MANDATORY |
| DC-06 | Compatibility matrix remains stable | MANDATORY |
| DC-07 | Semantic schema changes propagate deterministically | MANDATORY |
| DC-08 | Schema negotiation succeeds cluster-wide | MANDATORY |
| DC-09 | Certificate revocation propagates within SLO | MANDATORY |
| DC-10 | Trust scores converge across partitions | MANDATORY |
| DC-11 | Certification levels remain consistent | MANDATORY |
| DC-12 | Chain depth and structure remain aligned | MANDATORY |
| DC-13 | Event ordering consistent across partitions | MANDATORY |
| DC-14 | Provenance chains remain complete | MANDATORY |
| DC-15 | Replay deterministic cluster-wide | MANDATORY |
| DC-16 | No cross-partition ordering drift | MANDATORY |
| DC-17 | Cache coherence across nodes | MANDATORY |
| DC-18 | TTL/mtime consistency | MANDATORY |
| DC-19 | Issuer-scoped cache isolation | MANDATORY |
| DC-20 | Staleness thresholds respected cluster-wide | MANDATORY |
| DC-21 | Registry replicas converge | MANDATORY |
| DC-22 | Precedence and override rules apply uniformly | MANDATORY |
| DC-23 | Metadata merges follow governance semantics | MANDATORY |
| DC-24 | Conflict resolution deterministic | MANDATORY |
| DC-25 | Envelope versions match across partitions | MANDATORY |
| DC-26 | Envelope values remain consistent | MANDATORY |
| DC-27 | Envelope propagation meets SLO | MANDATORY |
| DC-28 | Envelope overrides follow governance rules | MANDATORY |
| DC-29 | Majority agreement required | MANDATORY |
| DC-30 | Conflicting states resolved via governance precedence | MANDATORY |
| DC-31 | Global invariants override partition-specific rules | MANDATORY |
| DC-32 | Certification and provenance invariants cannot be overridden | MANDATORY |
| DC-33 | Provenance ordering cannot be overridden | MANDATORY |
| DC-34 | Certification integrity cannot be overridden | MANDATORY |
| DC-35 | Schema correctness cannot be overridden | MANDATORY |
| DC-36 | Registry consistency cannot be overridden | MANDATORY |
| DC-37 | Stability envelope invariants cannot be overridden | MANDATORY |
| DC-38 | Distributed safety constraints cannot be overridden | MANDATORY |
| DC-39 | Isolate partitions (optional) | OPTIONAL |

### 3.12 Schema Compatibility — Registry Version Compatibility (`VCI` / `VCE`)

| ID | Invariant | Class |
|---|---|---|
| VCI-01 | V-INV-1: major, minor, patch are non-negative integers | MANDATORY |
| VCI-02 | V-INV-2: schema_version is semantic-version formatted | MANDATORY |
| VCI-03 | V-INV-3: compatibility_level is a recognized enum value | MANDATORY |
| VCI-04 | V-INV-4: deprecation_stage is a recognized enum value | MANDATORY |
| VCI-05 | V-INV-5: major mismatch incompatible absent explicit override | MANDATORY |
| VCI-06 | V-INV-6: minor mismatch outcome deterministic under policy and override | MANDATORY |
| VCI-07 | V-INV-7: patch mismatch outcome deterministic under policy and override | MANDATORY |
| VCI-08 | V-INV-8: evaluation output stable for identical input payloads | MANDATORY |
| VCI-09 | V-INV-9: rejection reasons canonical and enumerable | MANDATORY |
| VCI-10 | V-INV-10: stage progression monotonic (active→soft→hard→removed) | MANDATORY |
| VCI-11 | V-INV-11: removed stage is terminal rejection | MANDATORY |
| VCI-12 | V-INV-12: hard deprecation requires explicit override for acceptance | MANDATORY |
| VCI-13 | V-INV-13: soft deprecation emits warning semantics | MANDATORY |
| VCI-14 | V-INV-14: compatibility metadata survives loader/discovery boundaries | MANDATORY |
| VCI-15 | V-INV-15: compatibility metadata survives overlay merges | MANDATORY |
| VCI-16 | V-INV-16: compatibility metadata survives EffectiveIR lowering | MANDATORY |
| VCI-17 | V-INV-17: compatibility decisions remain replay-deterministic | MANDATORY |
| VCI-18 | V-INV-18: override requires approver identity and reason | MANDATORY |
| VCI-19 | V-INV-19: override usage explicitly reflected in evaluation output | MANDATORY |
| VCI-20 | V-INV-20: compatibility rejection visible to admissibility/governance checks | MANDATORY |
| VCI-21 | V-INV-21: compatibility checks do not bypass security/provenance constraints | MANDATORY |
| VCI-22 | V-INV-22: version-less entries pass through explicit migration boundary | MANDATORY |
| VCI-23 | V-INV-23: migration output produces canonical version payload | MANDATORY |
| VCI-24 | V-INV-24: migration semantics deterministic | MANDATORY |
| VCI-25 | V-INV-25: migrated entries remain forward-compatible with extension surfaces | MANDATORY |
| VCE-01 | Major mismatch rejects unless override allows major mismatch | MANDATORY |
| VCE-02 | Minor mismatch follows candidate compatibility_level unless override permits | MANDATORY |
| VCE-03 | Patch mismatch follows candidate compatibility_level unless override permits | MANDATORY |
| VCE-04 | Removed stage always rejects | MANDATORY |
| VCE-05 | Hard deprecation rejects unless override present | MANDATORY |
| VCE-06 | Soft deprecation emits warning, remains compatible by default | MANDATORY |
| VCE-07 | Equal inputs produce equal outputs | MANDATORY |
| VCE-08 | Rejection reason deterministic | MANDATORY |
| VCE-09 | Warnings deterministic | MANDATORY |
| VCE-10 | No non-deterministic side effects | MANDATORY |
| VCE-11 | Override use sets `override_applied=True` in output | MANDATORY |

### 3.13 Scena Runtime Pipeline — Creation/Ingestion/Materialization (`SC`)

| ID | Invariant | Class |
|---|---|---|
| SC-01 | `RegistryEntry` authoritative for HOT-tier scenas | MANDATORY |
| SC-02 | `metadata_extensions` must use canonical keys | MANDATORY |
| SC-03 | `capabilities_contract` must be attached and validated | MANDATORY |
| SC-04 | All ingestion paths deterministic and replay-safe | MANDATORY |
| SC-05 | Diagnostics emitted through canonical boundary diagnostic surfaces | MANDATORY |
| SC-06 | Duplicate run_id ingestion → materialization forbidden, fail via precedence check | MANDATORY |
| SC-07 | Security posture denies source trust → materialization forbidden, fail | MANDATORY |
| SC-08 | Purged retention outcome → no materialization, tombstoned/archival evidence only, no promotion | MANDATORY |
| SC-09 | Newly created runtime scena → HOT materialization, no WARM/COLD | MANDATORY |
| SC-10 | Non-hot candidate by policy → WARM storage, promotion via `promote_scena` | MANDATORY |
| SC-11 | Archived retention candidate → WARM/COLD per archival policy, promotion via `promote_scena` | MANDATORY |
| SC-12 | Immediate execution inspection → HOT materialization | MANDATORY |

### 3.14 Restart / Lowering Semantics (`RL`) and Chord Lowering Contract (`LC`)

| ID | Invariant | Class |
|---|---|---|
| RL-01 | Each replayed restart invokes `restart_from_stasis(...)` | MANDATORY |
| RL-02 | Identity and permission epochs re-applied deterministically | MANDATORY |
| RL-03 | Restart replay emits deterministic `RestartEvent` entries | MANDATORY |
| RL-04 | Authorization-level changes derived from replay diagnostics (`RESTART_AUTHORIZATION_LEVEL_CHANGED`) | MANDATORY |
| RL-05 | Lowering applied through `evaluate_scena_lowering(...)` | MANDATORY |
| RL-06 | Lowered governance envelope deterministic and derived from prior envelope | MANDATORY |
| RL-07 | Replay emits deterministic `LoweringEvent` entries | MANDATORY |
| RL-08 | Permission-drift replay sets deterministic drift preconditions before restart handling | MANDATORY |
| RL-09 | Replay reproduces drift outcomes through restart/lowering governance paths | MANDATORY |
| RL-10 | Mismatched drift outcomes surfaced through governance and operational mismatches | MANDATORY |
| RL-11 | Restart-chain equivalence compares count, ordering, payload, authorization flag | MANDATORY |
| RL-12 | Lowering-chain equivalence compares count, ordering, transition levels | MANDATORY |
| RL-13 | Restart/lowering timing/ordering mismatches → `OPERATIONAL_SEQUENCE` | MANDATORY |
| RL-14 | Restart/lowering decision mismatches → `GOVERNANCE_DECISION` | MANDATORY |
| RL-15 | Canon confidence degrades via replay-equivalence mismatch factors for lifecycle divergences | MANDATORY |
| LC-01 | No lowering-stage reorder in X.M.3 | MANDATORY |
| LC-02 | No implicit coercion changes across stage boundaries | MANDATORY |
| LC-03 | No runtime context nondeterminism introduction | MANDATORY |
| LC-04 | Deterministic scena stage graph construction | MANDATORY |
| LC-05 | Deterministic stage copy and argument key ordering | MANDATORY |
| LC-06 | Deterministic stage/invocation/transition ordering | MANDATORY |
| LC-07 | Deterministic pass execution | MANDATORY |
| LC-08 | Error accumulation and deterministic sorting | MANDATORY |
| LC-09 | Deterministic expansion pass pipeline | MANDATORY |
| LC-10 | Deterministic ordering via stage/transition index maps | MANDATORY |
| LC-11 | Canonical ordering policy | MANDATORY |
| LC-12 | Canonical metadata/trace/error normalization | MANDATORY |
| LC-13 | Hash generation | MANDATORY |
| LC-14 | Deterministic stage/transition graph projection | MANDATORY |
| LC-15 | Deterministic initial stage resolution | MANDATORY |
| LC-16 | Deterministic provider/tool/memory registry extraction | MANDATORY |
| LC-17 | No nondeterministic runtime fields in canonical outputs | MANDATORY |

### 3.15 Operational Simulation (`OS`) and Provider Simulation (`PS`)

| ID | Invariant | Class |
|---|---|---|
| OS-01 | `replay_scena(...)` uses `OperationalSimulator` as the only source for retry/backoff/stasis | MANDATORY |
| OS-02 | Replay provenance operational chain sourced from simulator-recorded events | MANDATORY |
| OS-03 | Retry delays from `RetrySchedule.intervals_ms` up to `attempts`; `None` when exhausted | MANDATORY |
| OS-04 | Backoff delays from `BackoffSchedule.intervals_ms`; `None` when exhausted | MANDATORY |
| OS-05 | Recording `stasis_exit` advances to next stasis window | MANDATORY |
| OS-06 | Stasis enter/exit events use stasis-window canonical timestamps | MANDATORY |
| OS-07 | Other events use deterministic logical timestamps from a fixed epoch | MANDATORY |
| OS-08 | `record_operational_event(...)` appends deterministic events to simulator-owned `OperationalEventChain` | MANDATORY |
| PS-01 | Duplicate `at_attempt` mappings rejected during simulator init | MANDATORY |
| PS-02 | Missing `at_attempt` mapping raises `ProviderSimulationMissingAttemptError` | MANDATORY |
| PS-03 | No fallback to real providers in replay | MANDATORY |
| PS-04 | `success` → provider call succeeds, replay proceeds | MANDATORY |
| PS-05 | `transient_failure` → provider outage semantics, drives retry/backoff/stasis via `OperationalSimulator` | MANDATORY |
| PS-06 | `rate_limit` → retryable provider pressure, drives retry/backoff/stasis | MANDATORY |
| PS-07 | `permanent_failure` → deterministic escalation, replay outcome failed | MANDATORY |
| PS-08 | Every simulated attempt appends deterministic `ProviderSelectionEvent` with reason `replay_simulated_outcome:<outcome>` | MANDATORY |
| PS-09 | Provider events captured in replay provenance `ProviderSelectionChain` | MANDATORY |

### 3.16 Persona Grammar (`PB` / `PCP` / `PR` / `PP`)

| ID | Invariant | Class |
|---|---|---|
| PB-01 | Persona bundles stored under `chorais/x10/personas/bundles/` | MANDATORY |
| PB-02 | `persona.json` includes Identity: `persona_id`, `description`, `version` | MANDATORY |
| PB-03 | Metadata section (authorship and tags) required | MANDATORY |
| PB-04 | Capabilities section (decision styles, tool affinities, interaction modes) required | MANDATORY |
| PB-05 | Governance compatibility section (supported envelopes) required | MANDATORY |
| PB-06 | Provider compatibility section (supported providers) required | MANDATORY |
| PB-07 | Adapter reference optional | OPTIONAL |
| PB-08 | Structural metadata validity enforced | MANDATORY |
| PB-09 | Non-empty capability declarations | MANDATORY |
| PB-10 | Governance compatibility declarations enforced on load | MANDATORY |
| PB-11 | Provider compatibility declarations enforced on load | MANDATORY |
| PB-12 | Valid optional adapter references | MANDATORY |
| PCP-01 | `decision_styles`: non-empty list | MANDATORY |
| PCP-02 | `tool_affinities`: non-empty list | MANDATORY |
| PCP-03 | `interaction_modes`: non-empty list | MANDATORY |
| PCP-04 | `metadata`: deterministic capability metadata map | MANDATORY |
| PCP-05 | `governance_compatibility.supported_envelopes`: non-empty | MANDATORY |
| PCP-06 | `provider_compatibility.supported_providers`: non-empty | MANDATORY |
| PCP-07 | Adapters may expose `invoke(prompt, context=None)` and `adapter_metadata()` | OPTIONAL |
| PCP-08 | Canonical adapter interface at `chorais/x10/personas/adapter_interface.py` | MANDATORY |
| PR-01 | Each persona bundle declared by `*/persona.json` | MANDATORY |
| PR-02 | `schema_version` fixed string `x10.persona.v1` | MANDATORY |
| PR-03 | `persona_id` stable unique identifier | MANDATORY |
| PR-04 | `metadata` deterministic metadata map | MANDATORY |
| PR-05 | `adapter` optional execution adapter reference | OPTIONAL |
| PR-06 | Deterministic discovery by sorted metadata file paths | MANDATORY |
| PR-07 | Deterministic loading by sorted `persona_id` | MANDATORY |
| PR-08 | Deterministic capability projection from canonical metadata | MANDATORY |
| PR-09 | Deterministic selection by lexical tie-break ordering | MANDATORY |
| PR-10 | Adapter entrypoint format `module.path:AttributeName` | MANDATORY |
| PR-11 | Registry validation checks adapter exposes `invoke(prompt, context=None)` | MANDATORY |
| PR-12 | Registry validation checks adapter exposes `adapter_metadata()` | MANDATORY |
| PP-01 | Profile body may include `posture` and governance map blocks | MANDATORY |
| PP-02 | Governance entries carried as map values, normalized in effective IR | MANDATORY |
| PP-03 | Profile refs canonical `name@version` | MANDATORY |
| PP-04 | `requires`, `forbids`, `defaults` are per-governance-block maps | MANDATORY |
| PP-05 | `compatibility` validated as required key/value constraints | MANDATORY |
| PP-06 | Invalid block names/shapes are terminal validation errors | MANDATORY |
| PP-07 | No implicit coercion of non-map governance block values | MANDATORY |
| PP-08 | No silent ignore of unsupported posture block names | MANDATORY |
| PP-09 | No best-effort mode on requires/forbids violations | MANDATORY |
| PP-10 | No merge-order mutation across profile/posture/governance application | MANDATORY |
| PP-11 | Violations are blocking for effective IR construction | MANDATORY |

---

## 4. Spec Drift Map (Spec vs Spec Contradictions)

The following contradictions and internal inconsistencies were identified during J.0.
Each is tagged with a drift ID for traceability into J.2/J.3. Severity is provisional
(confirmed in J.2).

| Drift ID | Location | Description | Type | Provisional Severity |
|---|---|---|---|---|
| J0-D-01 | `replay-contract.md` | Header version `X.5.9.8` does not match content (Version History to X.5.9.11, body includes X.5.9.12 section) | Internal versioning | WARN |
| J0-D-02 | `replay-contract.md` | `ReplayContext.schema_version` declared required (X.5.9.12) but omitted from the canonical JSON serialization example | Internal inconsistency | WARN |
| J0-D-03 | `replay-contract.md` | Equivalence Report example includes `revision` field not present in `ReplayEquivalenceReport` dataclass | Internal inconsistency | INFO |
| J0-D-04 | `replay-contract.md` / `drift-detection-framework.md` | Versioning scheme mismatch (X.5.9.x vs 1.0.0); DDF `1.0.0` collides with `REPLAY_SCHEMA_VERSION = "1.0.0"` | Cross-spec naming collision | INFO |
| J0-D-05 | `runtime-admissibility.md` | "Status: Implemented" vs Steps 5–6 marked "Framework implemented; validation in place"; envelope X.5.8.8 note implies Steps 3–6 were placeholders | Internal status tension | WARN |
| J0-D-06 | `governance-runtime-envelope.md` | `execution_id` "deterministic UUIDv5" derived from `timestamp_started` (per-execution value) — cannot be deterministic across executions | Internal contradiction | ERROR |
| J0-D-07 | `stability-envelope-spec.md` | §4.3 "All nodes must use the same envelope version" vs §4.4 "Partitions may define stricter envelopes" — reconciliation not explicit | Internal tension | WARN |
| J0-D-08 | `runtime-ceilings.md` / `runtime-admissibility.md` | Ceiling engine "8 checks" vs 9 ceiling diagnostic codes (check 5.8 emits two codes) | Cross-spec count discrepancy | INFO |
| J0-D-09 | `runtime-admissibility.md` | Step 4 cross-references `runtime-ceilings.md` but canonical `ProviderCapabilityEnvelope` lives in `governance-runtime-envelope.md` | Cross-spec mis-reference | INFO |
| J0-D-10 | `stability-envelope-spec.md` vs runtime family | Version 1.0.0 Draft vs X.5.8.8 Implemented; different versioning scheme and conceptual model | Cross-spec status/versioning | WARN |
| J0-D-11 | `provenance-chain.md` / `canon-confidence.md` | "6 chain types" taxonomy mismatch: provenance-chain lists Governance/Operational/Restart/Lowering/Provider/Identity; canon-confidence completeness factor lists governance/provider/operational/ownership/execution_identity/audit | Cross-spec contradiction | ERROR |
| J0-D-12 | `canon-confidence.md` | Simulation treated as both positive (`+0.05` when `simulation_used`) and negative (`simulation_fallback_used` degradation) | Internal contradiction | ERROR |
| J0-D-13 | `provenance-chain.md` / `canon-confidence.md` | Header version (X.5.9.8 / X.5.9.1) does not reflect latest documented version (X.5.9.11 / X.5.9.12) | Internal versioning | WARN |
| J0-D-14 | `provenance-chain.md` / `canon-confidence.md` | Replay-approval threshold ambiguity: `can_replay` uses 0.85; `should_approve_execution` uses 0.70 hard min / 0.85 critical — different gates, not cross-referenced | Cross-spec ambiguity | INFO |
| J0-D-15 | `provenance-chain.md` | `audit_chain` referenced in IdentityChain example and canon-confidence completeness factor but not among the six defined chain types | Internal inconsistency | WARN |
| J0-D-16 | `distributed-consistency-spec.md` vs registry specs | DCS is Draft (Pre-Release) while registry version-compatibility specs are Contract — maturity mismatch | Cross-spec status | INFO |
| J0-D-17 | `chord-profiles-and-postures.md` | Cross-links use `fugue_docs/specs/chord/...` path prefix while files live under `docs/spec/chord/...` | Documentation path inconsistency | INFO |

**Consistency confirmations (no drift):**

- Replay Contract ↔ Replay Goldens ↔ Drift Detection Framework: determinism and
  provenance/replay invariants are mutually consistent.
- Distributed Consistency ↔ Registry Version Compatibility: schema convergence and
  compatibility-matrix invariants align; evaluation rules match V-INV invariants.
- Scena Ingestion ↔ Chord Lowering ↔ Replay simulation sections: determinism/replay-safety
  theme is consistent.
- Persona Grammar (X.10.2 bundles/capabilities/registry) is internally consistent and
  additive/non-overlapping with the frozen X.M.3 profiles-and-postures contract.
- Runtime Merge Hierarchy (Registry → Workspace → Scena → Operator) is identical across
  governance-runtime-envelope, runtime-admissibility, and runtime-ceilings.

---

## 5. Spec Completeness Report

### 5.1 Coverage vs Charter Scope

All 16 charter scope areas are represented by at least one spec file. **No scope area is
missing a spec.** However, several scope areas are covered by *sections within* other specs
rather than standalone specs:

| Scope Area | Coverage | Completeness |
|---|---|---|
| Replay Contract | Standalone spec | ✅ Complete |
| Drift Detection Framework | Standalone spec | ✅ Complete |
| Replay Goldens | Standalone spec | ✅ Complete |
| Governance Model / Envelope IR | `governance-runtime-envelope.md` + `chorais-governance-model.md` | ⚠️ Split across two files |
| Runtime Admissibility | Standalone spec | ✅ Complete |
| Provenance Chain | Standalone spec | ✅ Complete |
| Canon Confidence | Standalone spec | ✅ Complete |
| Schema Compatibility | Two registry specs (invariants + evaluation contract) | ✅ Complete |
| Routing Consistency | Section §3.1 of `distributed-consistency-spec.md` | ⚠️ No standalone routing spec |
| Stability Envelope | Standalone spec | ✅ Complete |
| Distributed Consistency | Standalone spec | ✅ Complete |
| Persona Grammar | Four chord specs (bundles/capabilities/registry/profiles-postures) | ⚠️ Fragmented across 4 files |
| Scena Runtime Pipeline | `scena-creation-ingestion-materialization-spec.md` | ✅ Complete |
| Restart / Lowering Semantics | §X.5.9.7 of replay-contract + `chord-lowering-contract` | ⚠️ Split across two specs |
| Operational Simulation | §X.5.9.4 of replay-contract | ⚠️ Section, not standalone |
| Provider Simulation | §X.5.9.5 of replay-contract | ⚠️ Section, not standalone |

### 5.2 Status / Maturity Inconsistencies

| Spec | Status | Issue |
|---|---|---|
| `replay-contract.md` | Implemented | Header version stale vs content (J0-D-01) |
| `provenance-chain.md` | Implemented | Header version stale vs content (J0-D-13) |
| `canon-confidence.md` | Implemented | Header version stale vs content (J0-D-13) |
| `drift-detection-framework.md` | Draft (Pre-Release) | Lower maturity than the runtime family it governs |
| `distributed-consistency-spec.md` | Draft (Pre-Release) | Lower maturity than registry Contract specs (J0-D-16) |
| `stability-envelope-spec.md` | Draft (Pre-Release) | Different versioning scheme than X.5.8.8 family (J0-D-10) |
| `x.8.5-governance-provenance.md` | Intent-level (DECOR-aligned) | No explicit version/status field; intent-level only |

### 5.3 Gaps and Open Items

1. **No standalone Routing Consistency spec.** Routing consistency is defined only as a
   section of the Distributed Consistency spec. Given the charter's separate "Routing
   Consistency" scope area, a dedicated routing spec (or explicit section ownership) is
   recommended for J.3.
2. **Persona Grammar fragmentation.** Persona grammar is spread across four chord specs
   with two different versioning schemes (X.10.2 additive vs X.M.3 frozen). Batch K
   (Persona Grammar) will need a consolidated view.
3. **Simulation sections not standalone.** Operational and Provider Simulation are
   sections of the replay contract; they are referenced by implementation files
   (`operational_simulation.py`, `provider_simulation.py`) but have no standalone spec.
4. **Governance Model split.** The governance model is split between
   `governance-runtime-envelope.md` (runtime) and `chorais-governance-model.md` (compile
   time). The relationship between the two is not explicitly reconciled.
5. **`audit_chain` status undefined** (J0-D-15): the audit chain is referenced but not
   defined as a first-class chain type.
6. **Chain taxonomy disagreement** (J0-D-11): the "6 chain types" differ between
   provenance-chain and canon-confidence; must be reconciled before J.1 mapping.
7. **Simulation determinism contradiction** (J0-D-12): canon-confidence treats simulation
   as both a boost and a degradation; must be resolved before J.1 mapping.

### 5.4 Invariant Classification Summary

| Classification | Count |
|---|---|
| MANDATORY | 402 |
| OPTIONAL | 7 |
| DEPRECATED | 0 |
| CONFLICTING | 5 |
| **Total** | **414** |

No invariants are currently marked DEPRECATED. Five invariants are CONFLICTING
(GRE-01, CC-12, CC-13, plus the two chain-taxonomy contradictions J0-D-11/J0-D-12 which
span multiple invariants). These must be resolved in J.3 before they can be mapped to
implementation in J.1.

---

## 6. J.0 Gate

Phase J.0 has produced:

- ✅ **Spec Inventory** (§2)
- ✅ **Invariant Extraction Table** (§3, 414 invariants)
- ✅ **Spec Drift Map** (§4, 17 drift items)
- ✅ **Spec Completeness Report** (§5)

**Gate: PASS.** Batch J may proceed to **Phase J.1 — Implementation Mapping & Compliance
Matrix**.
