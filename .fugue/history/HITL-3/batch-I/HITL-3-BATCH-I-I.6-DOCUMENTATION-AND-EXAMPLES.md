# HITL-3 Batch I — Phase I.6: Documentation & Examples

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Phase:** I.6 — Documentation & Examples
**Date:** 2026-09-21
**Status:** 🟢 DOCUMENTATION COMPLETE
**Scope:** Complete documentation set for Batch I (Phases I.1–I.6) plus a deterministic examples library.

---

## 1. Overview of Batch I

Batch I delivers the **runtime hydration and execution envelope integration** for the
Chorais runtime. It is the first batch that makes a compiled scena directly executable
by the runtime, and it is the first batch that is **replay-aware** and **drift-aware**.

The Batch I transformation chain is:

```
ScenaEffectiveIR (H-series)
    ↓  I.1  Runtime Hydration Layer
RuntimeScena
    ↓  I.2  Execution Envelope Integration
ExecutionEnvelope
    ↓  I.3  Runtime Validation
RuntimeValidationReport
    ↓  I.4  Runtime Diagnostics
RuntimeDiagnosticsBundle
    ↓  I.5  Runtime CLI Integration
CLI (run / debug / trace / governance)
    ↓  I.6  Documentation & Examples (this phase)
```

### 1.1 What Batch I Delivers

| Phase | Deliverable | Module |
|-------|-------------|--------|
| I.1 | `RuntimeScena` + hydration pipeline | `chorais/runtime/hydration.py` |
| I.2 | `ExecutionEnvelope` + hydration layer (new/replay) | `chorais/runtime/envelope.py` |
| I.3 | `RuntimeValidationReport` + validation layer | `chorais/runtime/validation.py` |
| I.4 | `RuntimeDiagnosticsBundle` + collector | `chorais/runtime/diagnostics.py` |
| I.5 | Runtime CLI integration layer | `chorais/cli/runtime_cli.py`, `chorais/cli/main.py` |
| I.6 | Documentation & examples | `HITL-3-BATCH-I-I.6-DOCUMENTATION-AND-EXAMPLES.md` |

### 1.2 Governing Contracts

Batch I is aligned with:

- **Governance contracts** — posture, requirements, forbids, compatibility.
- **Replay contract** — `ReplayContext`, `ReplayResult`, `ReplayEquivalenceReport`,
  `ProvenanceBundle`, `CanonConfidenceScore`.
- **Drift detection framework** — 7 detectors via `DriftDetectionCoordinator`.
- **Canonical serialization rules** — sorted keys, `,`/`:` separators, UTC timestamps,
  floats normalized to 6 decimals, explicit nulls, enums by value.

### 1.3 Key Design Decisions

1. **Replay is reconstruction, not re-hydration.** Replay reuses identity, determinism,
   lineage, governance, and provenance metadata from the lineage envelope; only ephemeral
   runtime objects (providers, persona, safety, resources) are re-hydrated.
2. **Replay Eligibility Check is mandatory.** Replay rejects partial, failed, missing-metadata,
   drifted, or schema-incompatible envelopes.
3. **Drift detection uses the existing framework.** The 7 detectors run through
   `DriftDetectionCoordinator`.
4. **CLI commands are extended, not replaced.** The existing `run`/`debug`/`trace`/`governance`
   behavior is preserved; the runtime pipeline is an additional path.
5. **Assembly handling is as-is.** No `AssemblyMerger`; assemblies hydrate/validate/collect
   without inheritance resolution (Batch H deviation preserved).

---

## 2. Runtime Hydration Layer (Phase I.1)

### 2.1 Purpose

`RuntimeHydrationLayer.hydrate(effective_ir, hub)` transforms a `ScenaEffectiveIR` into a
fully hydrated, immutable `RuntimeScena` that is directly executable by the runtime.

### 2.2 Hydration Pipeline

```
ScenaEffectiveIR
    ↓ ProviderHydration
    ↓ PersonaHydration
    ↓ SafetyHydration
    ↓ ResourceHydration
    ↓ TransitionHydration
    ↓ RuntimeScena
```

Each step is deterministic, preserves provenance, produces hydration logs, validates
runtime availability, and produces structured hydration errors on failure.

### 2.3 RuntimeScena Structure

`RuntimeScena` carries identity, runtime provider instances, persona context, safety
guards, resource handles, the transition graph, and provenance. It is immutable
(`frozen=True`, `slots=True`). See §14.2 for a full canonical example.

### 2.4 Hydration Logs

Each hydration step emits a `HydrationLogEntry`:

| Field | Meaning |
|-------|---------|
| `timestamp` | Deterministic (injected or logical) timestamp |
| `step` | `provider` \| `persona` \| `safety` \| `resource` \| `transition` |
| `resolved_object` | The object that was resolved |
| `provenance` | Origin reference for the resolved object |
| `ordering_index` | Stable index within the step |

### 2.5 Determinism Rules

- Providers ordered by canonical key.
- Persona binding resolves in a stable order.
- Safety guards and resources ordered by canonical key.
- Stages ordered by `source_order`, then canonical key; transitions by `source_order`, then target.
- Hydration logs emitted in a stable, ordered sequence.
- Canonical JSON/YAML output (sorted keys, stable separators).

---

## 3. Execution Envelope (Phase I.2)

### 3.1 Purpose

`ExecutionEnvelopeHydrationLayer` transforms `RuntimeScena → ExecutionEnvelope`. The
envelope is the immutable, deterministic runtime wrapper that bridges the
compiler/runtime boundary. It embeds the hydrated `RuntimeScena` and attaches execution
identity, determinism metadata, lineage metadata, governance metadata, and diagnostics.

### 3.2 Envelope Structure

`ExecutionEnvelope` carries:

- **Identity** — `envelope_id`, `run_id`, `scena_id`, `scena_name`, `scena_version`,
  `extends`, `parent_chain`.
- **Embedded RuntimeScena** — `embedded_runtime_scena`.
- **Execution mode** — `execution_mode` (`"new"` | `"replay"`).
- **Determinism metadata** — 7 hashes (see §9).
- **Lineage metadata** — `lineage_id`, `lineage_chain`, `origins`, `conflicts`,
  `inheritance_traces`.
- **Governance metadata** — `governance_posture`, `governance_requirements`,
  `governance_forbids`, `governance_compatibility`, `governance_validation_log`.
- **Execution context** — `workspace_id`, `posture`, `security_level`, `timestamp`,
  `parameters`, `environment`.
- **Diagnostics** — `envelope_hydration_logs`, `envelope_validation_logs`,
  `envelope_trace_events`.

### 3.3 New vs Replay Hydration

- **`hydrate_new()`** — full hydration: identity, determinism, lineage, governance,
  execution context, diagnostics.
- **`hydrate_replay()`** — reconstruction: reuse identity/determinism/lineage/governance
  from the lineage envelope; re-hydrate only ephemeral runtime objects.

### 3.4 Envelope Hydration Logs

`EnvelopeHydrationLogEntry` fields: `timestamp`, `step`
(`identity`|`determinism`|`lineage`|`governance`|`context`|`diagnostics`), `event_kind`,
`details`, `ordering_index`.

---

## 4. Runtime Validation (Phase I.3)

### 4.1 Purpose

`RuntimeValidationLayer.validate(runtime_scena, execution_envelope)` produces an
immutable `RuntimeValidationReport` that certifies correctness, availability,
compatibility, and determinism before execution begins.

### 4.2 Validation Pipeline

```
RuntimeScena + ExecutionEnvelope
    ↓ ProviderValidation
    ↓ PersonaValidation
    ↓ SafetyValidation
    ↓ ResourceValidation
    ↓ TransitionValidation
    ↓ DeterminismValidation
    ↓ GovernanceValidation
    ↓ RuntimeValidationReport
```

### 4.3 Validation Results

Each step produces a dict with `status`, `issues`, and a step-specific detail key:

| Step | Detail key |
|------|-----------|
| provider | `adapter_availability` |
| persona | `inheritance_compatibility` |
| safety | `posture_compatibility` |
| resource | `availability` |
| transition | `reachability` |
| determinism | `hash_verification` |
| governance | `posture_compatibility` |

### 4.4 Validation Status

`status` ∈ `{"pass", "warning", "error"}`. `is_valid` is `True` when status is `pass` or
`warning`. `error_count`/`warning_count` aggregate across all steps.

### 4.5 Error Model

Structured `ValidationError` with `error_code`, `message`, `location`, `provenance`,
`ordering_index`. Error codes are grouped by category (see the I.3 design doc): provider,
persona, safety, resource, transition, determinism, governance.

### 4.6 Replay-Aware Validation

- **Replay MUST NOT** regenerate identity/determinism/lineage/governance/provenance, or
  validate IR-level inheritance/merging.
- **Replay MUST** validate ephemeral object hydration, envelope reconstruction,
  determinism hash equality (not computation), lineage chain integrity, and
  `envelope_id`/scena identity match against the lineage record.

---

## 5. Runtime Diagnostics (Phase I.4)

### 5.1 Purpose

`RuntimeDiagnosticsCollector.collect(runtime_scena, execution_envelope,
validation_report, hub, timestamp)` produces an immutable `RuntimeDiagnosticsBundle`
that captures all runtime-level diagnostic information.

### 5.2 Bundle Structure

`RuntimeDiagnosticsBundle` carries:

- **Identity** — `scena_name`, `scena_version`, `envelope_id`, `envelope_mode`.
- **Hydration diagnostics (I.1)** — `provider_hydration_log`, `persona_hydration_log`,
  `safety_hydration_log`, `resource_hydration_log`, `transition_hydration_log`.
- **Validation diagnostics (I.3)** — `provider_validation_log`, `persona_validation_log`,
  `safety_validation_log`, `resource_validation_log`, `transition_validation_log`,
  `determinism_validation_log`, `governance_validation_log`.
- **Envelope diagnostics (I.2)** — `identity_hydration_log`, `determinism_hydration_log`,
  `lineage_hydration_log`, `governance_hydration_log`, `envelope_diagnostics_log`.
- **Replay diagnostics (replay only)** — `replay_identity_reconstruction_log`,
  `replay_determinism_reconstruction_log`, `replay_lineage_reconstruction_log`,
  `replay_governance_reconstruction_log`, `replay_ephemeral_hydration_log`.
- **Diagnostic events** — `hydration_events`, `validation_events`, `envelope_events`,
  `replay_events`.
- **Provenance** — `origins`, `conflicts`, `inheritance_traces`.

### 5.3 Log & Event Types

- `DiagnosticLogEntry` — `timestamp`, `log_step`, `object_name`, `object_id`, `status`,
  `message`, `details`, `provenance`, `ordering_index`.
- `DiagnosticEvent` — `event_type`, `timestamp`, `step_name`, `resolved_object`, `status`,
  `message`, `provenance`, `ordering_index`.

### 5.4 Replay Diagnostics

- **New mode** — full hydration/validation/envelope logs.
- **Replay mode** — reconstruction logs + ephemeral hydration logs only; MUST NOT
  regenerate identity/determinism/lineage/governance logs.

---

## 6. Runtime CLI Integration (Phase I.5)

### 6.1 Purpose

`chorais/cli/runtime_cli.py` exposes the Batch I pipeline through the CLI. It is
replay-aware and drift-aware. The existing `run`, `debug`, `trace`, and `governance`
commands are **extended**, not replaced.

### 6.2 Command Surface

| Command | Runtime flags |
|---------|---------------|
| `chorais run` | `--mode {new\|replay}`, `--envelope-in`, `--envelope-out`, `--replay-golden-validate` |
| `chorais debug` | `--hydration`, `--validation`, `--envelope`, `--replay`, `--drift` |
| `chorais trace` | `--hydration-events`, `--validation-events`, `--envelope-events`, `--replay-events`, `--drift-events` |
| `chorais governance` | `runtime` subcommand with `--posture`, `--requirements`, `--forbids`, `--compatibility`, `--drift` |

### 6.3 Deterministic Output

All CLI output uses canonical JSON (sorted keys, `,`/`:` separators), deterministic
ordering of logs/events, UTC timestamps, floats normalized to 6 decimals, explicit
nulls, and enum-by-value serialization. Hashing is SHA-256 over canonical JSON bytes.

---

## 7. Replay Contract Integration

### 7.1 Purpose

Replay integrates the Replay Contract (`chorais/runtime/replay_contract.py`,
`chorais/runtime/canon_confidence.py`). The CLI surfaces replay structures
deterministically through `build_replay_contract()`.

### 7.2 Replay Eligibility Check (MANDATORY)

Replay mode MUST NOT run unless the envelope passes all eligibility checks. The check
(`replay_eligibility_check()`) verifies presence and non-emptiness of identity,
determinism, lineage, governance, and provenance metadata, plus schema-version
compatibility. It rejects envelopes that are partial, failed, missing metadata, drifted,
or schema-incompatible.

### 7.3 Replay Structures

- **`ReplayContext`** — `effective_ir_hash`, `rge_hash`, `identity_chain`,
  `ceiling_snapshot`, `scena_snapshot`, `simulation_plan`, `schema_version`.
- **`ReplayResult`** — `governance_decisions`, `diagnostics`, `audit_record`,
  `trace_overlay`, `final_outcome`, `schema_version`.
- **`ReplayEquivalenceReport`** — `equivalent`, `mismatches`, `confidence`,
  `original_provenance_hash`, `replay_provenance_hash`, `provenance_hash_equal`.
- **`ProvenanceBundle`** — `identity_chain`, `governance_chain`, `operational_chain`,
  `restart_chain`, `lowering_chain`, `provider_chain`, `final_outcome`,
  `canon_confidence`, `schema_version`.
- **`CanonConfidenceScore`** — `score`, `factors`, `degradation_reasons`,
  `confidence_model_version`.

### 7.4 Replay Mismatch Domains

`ReplayMismatchDomain` enum: `governance_decision`, `identity_chain`,
`operational_sequence`, `provider_selection`, `concurrency_drift`, `audit`, `trace`,
`outcome`.

### 7.5 Canon Confidence Scoring

`compute_canon_confidence(replay_result, provenance, equivalence)` is pure and
deterministic. It evaluates determinism guarantees, identity continuity, and other
factors, applies degradation reasons, and clamps the score to `[0.0, 1.0]`.

### 7.6 Replay Goldens

`replay_golden_validate()` verifies provenance hash parity between the original envelope
and (optionally) a replay envelope, and surfaces a deterministic mismatch report.

---

## 8. Drift Detection Framework Integration

### 8.1 Purpose

Replay and CLI drift surfaces use the Drift Detection Framework
(`chorais/runtime/drift_detection_framework.py`). `run_drift_detection()` builds a
`DriftContext` per subsystem and runs all 7 detectors through `DriftDetectionCoordinator`.

### 8.2 The Seven Detectors

| # | Detector | Subsystem | Envelope source |
|---|----------|-----------|-----------------|
| 1 | Schema Drift Detector | `schema` | `envelope_determinism_hash` |
| 2 | Routing Drift Detector | `routing` | `envelope_construction_hash` |
| 3 | Certification Drift Detector | `certification` | `provider_resolution_hash` |
| 4 | Provenance Drift Detector | `provenance` | `lineage_id` |
| 5 | Fastlane Cache Drift Detector | `fastlane` | `transition_graph_hash` |
| 6 | Distributed Consistency Drift Detector | `distributed_consistency` | `resource_resolution_hash` |
| 7 | Stability Envelope Drift Detector | `stability_envelope` | `safety_resolution_hash` |

### 8.3 Drift Severity

`DriftSeverity` enum: `info`, `warning`, `error`, `critical`.

### 8.4 Drift Event Fields

`DriftDetectionResult.to_dict()` produces: `drift_id`, `timestamp`, `subsystem`,
`metric_name`, `observed_value`, `expected_value`, `deviation`, `drift_type`,
`severity`, `drift_category`, `context_id`, `affected_nodes`, `affected_partitions`,
`tolerance`, `tolerance_exceeded`, `min_bound`, `max_bound`, `self_healing`,
`self_healing_action`, `requires_governance`, `governance_escalated`,
`governance_escalation_reason`, `governance_policy_applied`, `provenance_chain_id`,
`provenance_entry_id`, `detector_hash`.

### 8.5 Drift Report

`run_drift_detection()` returns `drift_detected`, `total_drifts`, `statistics`
(`get_total_drift_stats()`), `drift_events`, and `critical_drifts`.

---

## 9. Determinism Guarantees

### 9.1 The Seven Determinism Hashes

| Hash | Computed from |
|------|---------------|
| `provider_resolution_hash` | provider instances + config |
| `persona_resolution_hash` | persona context + inheritance chain |
| `safety_resolution_hash` | safety guards + posture |
| `resource_resolution_hash` | resource handles |
| `transition_graph_hash` | stages + transition graph |
| `envelope_construction_hash` | envelope structure + metadata |
| `envelope_determinism_hash` | canonical hash of all determinism hashes combined |

### 9.2 Replay Determinism Guarantee

- Identical `envelope_id` across replays.
- Identical all determinism hashes across replays.
- Identical lineage metadata across replays.
- Identical governance metadata across replays.
- Deterministic JSON/YAML output across replays.

### 9.3 Canonical Serialization Rules

- Sorted keys.
- Fixed separators `,` and `:`.
- UTC timestamps `YYYY-MM-DDTHH:MM:SSZ`.
- Floats normalized to 6 decimals.
- Explicit nulls.
- Enum values serialized by value.
- Hashing: SHA-256 over canonical JSON bytes.

---

## 10. Provenance Chain

### 10.1 Purpose

Provenance is carried forward from the H-series through every Batch I phase. It is
preserved (never regenerated) during replay.

### 10.2 Provenance Fields

- **`origins`** — mapping of origin references.
- **`conflicts`** — tuple of conflict records.
- **`inheritance_traces`** — tuple of inheritance trace records.

These are carried through `RuntimeScena` → `ExecutionEnvelope` → `RuntimeValidationReport`
→ `RuntimeDiagnosticsBundle`, and into the `ProvenanceBundle` of the Replay Contract.

### 10.3 Provenance Bundle

The `ProvenanceBundle` adds replay-specific chains: `identity_chain`,
`governance_chain`, `operational_chain`, `restart_chain`, `lowering_chain`,
`provider_chain`, and `final_outcome`.

---

## 11. Governance Envelope Metadata

### 11.1 Purpose

Governance metadata is extracted from `ScenaEffectiveIR.governance_envelope` and carried
into the `ExecutionEnvelope`.

### 11.2 Governance Fields

- **`governance_posture`** — resolved posture string (e.g. `"default"`).
- **`governance_requirements`** — list of governance requirements.
- **`governance_forbids`** — list of governance forbids.
- **`governance_compatibility`** — list of compatible profiles.
- **`governance_validation_log`** — structured governance validation results.

### 11.3 Replay Rule

Replay MUST NOT re-validate or recompute governance metadata. It is reused from the
lineage record.

---

## 12. Assembly Handling (Batch H Deviation)

### 12.1 Recorded Deviation

Batch H deviation 2.2: assembly inheritance is **declared** but **unresolved**. No
`AssemblyMerger` exists.

### 12.2 How Batch I Handles Assemblies

- **Hydrate assemblies as-is** (carried in `RuntimeScena`).
- **Validate assemblies as-is** (provider/persona/safety/resource/transition availability).
- **Collect diagnostics as-is**.
- **No `AssemblyMerger`.**
- **No inheritance resolution.**
- Assembly identity is preserved in lineage (`origins`, `conflicts`, `inheritance_traces`).
- Assembly inheritance resolution is **deferred to Batch J or K**.

### 12.3 Example Assembly Envelope

See §14.3.7 for an example envelope produced from a scena that declares an assembly.

---

## 13. Full CLI Walkthroughs

The following walkthroughs use the example scena `Flow@1.0` (see §14.1.7). All output is
canonical JSON. Placeholder hashes are 64-char SHA-256 hex strings.

### 13.1 `chorais run --mode new`

```bash
chorais run flow.chord --mode new --envelope-out envelope.json
```

Produces the full runtime pipeline output: `envelope`, `validation`, `diagnostics`,
`drift`, and `replay_contract`. The envelope is also written to `envelope.json` in
canonical JSON.

### 13.2 `chorais run --mode replay --envelope-in envelope.json`

```bash
chorais run flow.chord --mode replay --envelope-in envelope.json
```

Runs the Replay Eligibility Check, then reconstructs the envelope deterministically,
re-hydrating only ephemeral runtime objects. Identity, determinism, lineage, governance,
and provenance metadata are reused from the lineage envelope.

### 13.3 `chorais debug --hydration`

```bash
chorais debug envelope.json --hydration
```

Shows runtime hydration logs for the envelope.

### 13.4 `chorais trace --replay-events`

```bash
chorais trace envelope.json --replay-events
```

Shows replay reconstruction events.

### 13.5 `chorais governance --drift`

```bash
chorais governance envelope.json runtime --drift
```

Shows governance drift events.

### 13.6 `chorais run --replay-golden-validate`

```bash
chorais run flow.chord --mode replay --envelope-in envelope.json --replay-golden-validate
```

Runs replay-golden validation and surfaces the report (provenance hash parity, mismatch
report).

---

## 14. Full Examples Library

> **Determinism note.** All examples below are deterministic and use canonical JSON
> (sorted keys, `,`/`:` separators, UTC timestamps, floats to 6 decimals, explicit
> nulls, enums by value). Hash values are illustrative 64-char SHA-256 hex strings that
> are stable for a given input; they are reproduced verbatim across replays.

### 14.1 Example Scena Files

#### 14.1.1 Minimal scena

```chord
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
scena > Minimal@1.0 {
  run { chorus: Suite@1.0 }
  stage Start {
    goto End
  }
  stage End {}
}
```

#### 14.1.2 Scena with providers

```chord
scena > Providers@1.0 {
  run { chorus: Suite@1.0 }
  providers {
    llm: "openai-gpt4"
    search: "google"
  }
  stage Start {
    tool greet_user(text: "hello", provider_id: "llm")
    goto End
  }
  stage End {}
}
```

#### 14.1.3 Scena with persona

```chord
scena > Persona@1.0 {
  run { chorus: Suite@1.0 }
  uses {
    persona Analyst@1.0 as analyst
  }
  stage Start {
    goto End
  }
  stage End {}
}
```

#### 14.1.4 Scena with safety

```chord
scena > Safety@1.0 {
  run { chorus: Suite@1.0 }
  safety {
    guard: {
      pipeline: "default"
    }
  }
  stage Start {
    goto End
  }
  stage End {}
}
```

#### 14.1.5 Scena with resources

```chord
scena > Resources@1.0 {
  run { chorus: Suite@1.0 }
  resources {
    compute {
      cores: 4
    }
  }
  stage Start {
    goto End
  }
  stage End {}
}
```

#### 14.1.6 Scena with transitions

```chord
scena > Transitions@1.0 {
  run { chorus: Suite@1.0 }
  stage Start {
    goto Validate
  }
  stage Validate {
    on_error End
    goto End
  }
  stage End {}
}
```

#### 14.1.7 Scena with assemblies (as-is)

```chord
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}
scena > Flow@1.0 {
  run { chorus: Suite@1.0 }
  uses {
    persona Analyst@1.0 as analyst
  }
  providers {
    llm: "openai-gpt4"
    search: "google"
  }
  safety {
    guard: {
      pipeline: "default"
    }
  }
  resources {
    compute {
      cores: 4
    }
  }
  stage Start {
    tool greet_user(text: "hello", provider_id: "llm")
    goto End
  }
  stage End {}
}
```

### 14.2 Example Hydrated RuntimeScena

Canonical JSON of the hydrated `RuntimeScena` for `Flow@1.0`:

```json
{
  "scena_id": "Flow@1.0",
  "scena_name": "Flow",
  "scena_version": "1.0",
  "extends": null,
  "parent_chain": [],
  "providers": {
    "llm": {
      "alias": "llm",
      "provider_name": "openai-gpt4",
      "config": {},
      "ordering_index": 0
    },
    "search": {
      "alias": "search",
      "provider_name": "google",
      "config": {},
      "ordering_index": 1
    }
  },
  "provider_config": {
    "llm": {},
    "search": {}
  },
  "persona": {
    "name": "Analyst",
    "inheritance_chain": [],
    "ordering_index": 0
  },
  "persona_inheritance_chain": [],
  "safety_guards": [
    {
      "name": "guard",
      "pipeline_name": "default",
      "posture": "default",
      "ordering_index": 0,
      "config": {}
    }
  ],
  "safety_posture": "default",
  "resources": {
    "compute": {
      "name": "compute",
      "category": "compute",
      "descriptor": {
        "cores": 4
      },
      "ordering_index": 0
    }
  },
  "entry_stage": "Start",
  "stages": {
    "End": {
      "id": "End",
      "name": "End",
      "invocations": [],
      "transitions": [],
      "source_order": 1,
      "origin": null
    },
    "Start": {
      "id": "Start",
      "name": "Start",
      "invocations": [
        {
          "tool": "greet_user",
          "text": "hello",
          "provider_id": "llm"
        }
      ],
      "transitions": [
        {
          "kind": "goto",
          "target_stage": "End",
          "predicate": null,
          "source_order": 0,
          "origin": null
        }
      ],
      "source_order": 0,
      "origin": null
    }
  },
  "transition_graph": {
    "End": [],
    "Start": [
      {
        "kind": "goto",
        "target_stage": "End",
        "predicate": null,
        "source_order": 0,
        "origin": null
      }
    ]
  },
  "origins": {},
  "conflicts": [],
  "inheritance_traces": [],
  "hydration_logs": [
    {
      "timestamp": "t0",
      "step": "provider",
      "resolved_object": "llm",
      "provenance": "providers.values",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "step": "provider",
      "resolved_object": "search",
      "provenance": "providers.values",
      "ordering_index": 1
    },
    {
      "timestamp": "t0",
      "step": "persona",
      "resolved_object": "Analyst",
      "provenance": "uses",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "step": "safety",
      "resolved_object": "guard",
      "provenance": "safety.values",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "step": "resource",
      "resolved_object": "compute",
      "provenance": "resources.categories",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "step": "transition",
      "resolved_object": "Start",
      "provenance": "stages",
      "ordering_index": 0
    }
  ]
}
```

### 14.3 Example ExecutionEnvelope

#### 14.3.1 Identity

```json
{
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "run_id": "run-001",
  "scena_id": "Flow@1.0",
  "scena_name": "Flow",
  "scena_version": "1.0",
  "extends": null,
  "parent_chain": [],
  "execution_mode": "new"
}
```

#### 14.3.2 Determinism metadata

```json
{
  "provider_resolution_hash": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
  "persona_resolution_hash": "b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3",
  "safety_resolution_hash": "c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4",
  "resource_resolution_hash": "d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5",
  "transition_graph_hash": "e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6",
  "envelope_construction_hash": "f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7",
  "envelope_determinism_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8"
}
```

#### 14.3.3 Lineage metadata

```json
{
  "lineage_id": "7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c",
  "lineage_chain": [
    "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c"
  ],
  "origins": {},
  "conflicts": [],
  "inheritance_traces": []
}
```

#### 14.3.4 Governance metadata

```json
{
  "governance_posture": "default",
  "governance_requirements": [],
  "governance_forbids": [],
  "governance_compatibility": [],
  "governance_validation_log": []
}
```

#### 14.3.5 Execution context

```json
{
  "workspace_id": null,
  "posture": "default",
  "security_level": "authorized",
  "timestamp": "t0",
  "parameters": {},
  "environment": {}
}
```

#### 14.3.6 Diagnostics

```json
{
  "envelope_hydration_logs": [
    {
      "timestamp": "t0",
      "step": "identity",
      "event_kind": "envelope_id_generated",
      "details": "envelope_id=9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "step": "determinism",
      "event_kind": "hash_computed",
      "details": "envelope_determinism_hash=a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
      "ordering_index": 1
    },
    {
      "timestamp": "t0",
      "step": "lineage",
      "event_kind": "lineage_initialized",
      "details": "lineage_id=7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c",
      "ordering_index": 2
    },
    {
      "timestamp": "t0",
      "step": "governance",
      "event_kind": "governance_validated",
      "details": "posture=default",
      "ordering_index": 3
    }
  ],
  "envelope_validation_logs": [],
  "envelope_trace_events": []
}
```

#### 14.3.7 Full canonical envelope (assemblies as-is)

The full `ExecutionEnvelope.to_canonical_dict()` for `Flow@1.0` (assemblies hydrate
as-is; no inheritance resolution):

```json
{
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "run_id": "run-001",
  "scena_id": "Flow@1.0",
  "scena_name": "Flow",
  "scena_version": "1.0",
  "extends": null,
  "parent_chain": [],
  "execution_mode": "new",
  "provider_resolution_hash": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
  "persona_resolution_hash": "b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3",
  "safety_resolution_hash": "c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4",
  "resource_resolution_hash": "d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5",
  "transition_graph_hash": "e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6",
  "envelope_construction_hash": "f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7",
  "envelope_determinism_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
  "lineage_id": "7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c",
  "lineage_chain": [
    "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c"
  ],
  "origins": {},
  "conflicts": [],
  "inheritance_traces": [],
  "governance_posture": "default",
  "governance_requirements": [],
  "governance_forbids": [],
  "governance_compatibility": [],
  "workspace_id": null,
  "posture": "default",
  "security_level": "authorized",
  "timestamp": "t0",
  "parameters": {},
  "environment": {},
  "envelope_hydration_logs": [
    {
      "timestamp": "t0",
      "step": "identity",
      "event_kind": "envelope_id_generated",
      "details": "envelope_id=9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "step": "determinism",
      "event_kind": "hash_computed",
      "details": "envelope_determinism_hash=a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
      "ordering_index": 1
    },
    {
      "timestamp": "t0",
      "step": "lineage",
      "event_kind": "lineage_initialized",
      "details": "lineage_id=7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c",
      "ordering_index": 2
    },
    {
      "timestamp": "t0",
      "step": "governance",
      "event_kind": "governance_validated",
      "details": "posture=default",
      "ordering_index": 3
    }
  ],
  "envelope_validation_logs": [],
  "envelope_trace_events": []
}
```

### 14.4 Example RuntimeValidationReport

Canonical JSON of the `RuntimeValidationReport` for `Flow@1.0` (status `pass`):

```json
{
  "scena_id": "Flow@1.0",
  "scena_name": "Flow",
  "scena_version": "1.0",
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "envelope_mode": "new",
  "validation_timestamp": "t0",
  "status": "pass",
  "error_count": 0,
  "warning_count": 0,
  "is_valid": true,
  "provider_validation": {
    "status": "pass",
    "issues": [],
    "adapter_availability": true
  },
  "persona_validation": {
    "status": "pass",
    "issues": [],
    "inheritance_compatibility": true
  },
  "safety_validation": {
    "status": "pass",
    "issues": [],
    "posture_compatibility": true
  },
  "resource_validation": {
    "status": "pass",
    "issues": [],
    "availability": true
  },
  "transition_validation": {
    "status": "pass",
    "issues": [],
    "reachability": true
  },
  "determinism_validation": {
    "status": "pass",
    "issues": [],
    "hash_verification": true
  },
  "governance_validation": {
    "status": "pass",
    "issues": [],
    "posture_compatibility": true
  },
  "provider_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "provider",
      "result": "pass",
      "object_name": "llm",
      "object_id": "openai-gpt4",
      "message": "provider adapter available",
      "provenance": "providers.values",
      "ordering_index": 0
    },
    {
      "timestamp": "t0",
      "validation_step": "provider",
      "result": "pass",
      "object_name": "search",
      "object_id": "google",
      "message": "provider adapter available",
      "provenance": "providers.values",
      "ordering_index": 1
    }
  ],
  "persona_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "persona",
      "result": "pass",
      "object_name": "Analyst",
      "object_id": "Analyst@1.0",
      "message": "persona context valid",
      "provenance": "uses",
      "ordering_index": 0
    }
  ],
  "safety_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "safety",
      "result": "pass",
      "object_name": "guard",
      "object_id": "default",
      "message": "safety guard compatible",
      "provenance": "safety.values",
      "ordering_index": 0
    }
  ],
  "resource_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "resource",
      "result": "pass",
      "object_name": "compute",
      "object_id": "compute",
      "message": "resource available",
      "provenance": "resources.categories",
      "ordering_index": 0
    }
  ],
  "transition_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "transition",
      "result": "pass",
      "object_name": "Start",
      "object_id": "End",
      "message": "transition target reachable",
      "provenance": "stages",
      "ordering_index": 0
    }
  ],
  "determinism_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "determinism",
      "result": "pass",
      "object_name": "envelope_determinism_hash",
      "object_id": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
      "message": "determinism hash valid",
      "provenance": "envelope",
      "ordering_index": 0
    }
  ],
  "governance_validation_log": [
    {
      "timestamp": "t0",
      "validation_step": "governance",
      "result": "pass",
      "object_name": "default",
      "object_id": "default",
      "message": "governance posture valid",
      "provenance": "governance_envelope",
      "ordering_index": 0
    }
  ],
  "origins": {},
  "conflicts": [],
  "inheritance_traces": []
}
```

### 14.5 Example RuntimeDiagnosticsBundle

Canonical JSON of the `RuntimeDiagnosticsBundle` for `Flow@1.0` (new mode):

```json
{
  "scena_name": "Flow",
  "scena_version": "1.0",
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "envelope_mode": "new",
  "provider_hydration_log": [
    {
      "timestamp": "t0",
      "log_step": "provider_hydration",
      "object_name": "llm",
      "object_id": "openai-gpt4",
      "status": "complete",
      "message": "provider hydrated",
      "details": {},
      "provenance": {},
      "ordering_index": 0
    }
  ],
  "persona_hydration_log": [],
  "safety_hydration_log": [],
  "resource_hydration_log": [],
  "transition_hydration_log": [],
  "provider_validation_log": [],
  "persona_validation_log": [],
  "safety_validation_log": [],
  "resource_validation_log": [],
  "transition_validation_log": [],
  "determinism_validation_log": [],
  "governance_validation_log": [],
  "identity_hydration_log": [],
  "determinism_hydration_log": [],
  "lineage_hydration_log": [],
  "governance_hydration_log": [],
  "envelope_diagnostics_log": [],
  "replay_identity_reconstruction_log": [],
  "replay_determinism_reconstruction_log": [],
  "replay_lineage_reconstruction_log": [],
  "replay_governance_reconstruction_log": [],
  "replay_ephemeral_hydration_log": [],
  "hydration_events": [
    {
      "event_type": "HYDRATION_PROVIDER_EVENT",
      "timestamp": "t0",
      "step_name": "provider",
      "resolved_object": "llm",
      "status": "success",
      "message": "provider hydrated",
      "provenance": {},
      "ordering_index": 0
    }
  ],
  "validation_events": [
    {
      "event_type": "VALIDATION_DETERMINISM_EVENT",
      "timestamp": "t0",
      "step_name": "determinism",
      "resolved_object": "envelope_determinism_hash",
      "status": "success",
      "message": "determinism hash valid",
      "provenance": {},
      "ordering_index": 0
    }
  ],
  "envelope_events": [],
  "replay_events": [],
  "origins": {},
  "conflicts": [],
  "inheritance_traces": []
}
```

### 14.6 Example ReplayContext

Canonical JSON of the `ReplayContext` for `Flow@1.0`:

```json
{
  "effective_ir_hash": "f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7",
  "rge_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
  "identity_chain": {
    "initiator_identity": {
      "id": "system",
      "type": "system"
    },
    "execution_identity_events": [
      {
        "at": "t0",
        "identity": {
          "id": "Flow@1.0",
          "type": "scena"
        },
        "scope": "scena",
        "reason": "replay_reconstruction"
      }
    ],
    "ownership_events": []
  },
  "ceiling_snapshot": {
    "recursion_depth": 0,
    "persona_hop_count": 0,
    "cluster_fanout": 0,
    "assembly_depth": 0,
    "chorus_concurrency": 0,
    "scena_parallelism": 0,
    "active_task_count": 0,
    "spawned_persona_count": 0,
    "spawned_cluster_count": 0
  },
  "scena_snapshot": {
    "scena_id": "Flow@1.0",
    "state": "replay",
    "restart_count": 0,
    "lowered": false,
    "permission_drift_detected": false
  },
  "simulation_plan": {
    "retry_schedule": {
      "attempts": 0,
      "pattern": "fixed",
      "intervals_ms": []
    },
    "backoff_schedule": {
      "pattern": "fixed",
      "intervals_ms": []
    }
  },
  "schema_version": "1.0.0"
}
```

### 14.7 Example ReplayResult

Canonical JSON of the `ReplayResult` for `Flow@1.0`:

```json
{
  "governance_decisions": {
    "decisions": []
  },
  "diagnostics": [],
  "audit_record": {
    "execution_id": "run-001",
    "rge_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
    "effective_ir_hash": "f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7",
    "admissibility": {
      "allowed": true
    },
    "provider_selection": {
      "provider": null,
      "model_family": null,
      "model_version": null,
      "tool_classes": [],
      "tool_capabilities": [],
      "memory_type": null,
      "embedding_provider": null,
      "external_api_class": null,
      "plugin_compatibility_class": null
    },
    "ceiling_state": {
      "recursion_depth": 0,
      "persona_hops": 0,
      "cluster_fanout": 0,
      "assembly_depth": 0,
      "chorus_concurrency": 0,
      "scena_parallelism": 0,
      "active_tasks": 0,
      "spawned_personas": 0,
      "spawned_clusters": 0
    },
    "identity": {
      "execution_id": "run-001",
      "scena_id": "Flow@1.0",
      "workspace_id": "",
      "initiator_identity": "system",
      "owner_identity": "system",
      "effective_execution_identity": "system",
      "operator_id": null,
      "persona_id": null,
      "cluster_id": null,
      "assembly_id": null,
      "chorus_id": null,
      "timestamp_started": "t0"
    },
    "events": []
  },
  "trace_overlay": {
    "admissibility_decision": true,
    "diagnostics": []
  },
  "final_outcome": "success",
  "schema_version": "1.0.0"
}
```

### 14.8 Example ReplayEquivalenceReport

Canonical JSON of the `ReplayEquivalenceReport` for `Flow@1.0` (equivalent):

```json
{
  "equivalent": true,
  "mismatches": [],
  "original_provenance_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
  "replay_provenance_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
  "provenance_hash_equal": true,
  "confidence": {
    "score": 1.0,
    "factors": [],
    "degradation_reasons": [],
    "confidence_model_version": "1.0.0"
  }
}
```

### 14.9 Example ProvenanceBundle

Canonical JSON of the `ProvenanceBundle` for `Flow@1.0`:

```json
{
  "identity_chain": {
    "initiator_identity": {
      "id": "system",
      "type": "system"
    },
    "execution_identity_events": [
      {
        "at": "t0",
        "identity": {
          "id": "Flow@1.0",
          "type": "scena"
        },
        "scope": "scena",
        "reason": "replay_reconstruction"
      }
    ],
    "ownership_events": []
  },
  "governance_chain": {
    "decisions": []
  },
  "operational_chain": {
    "events": []
  },
  "restart_chain": {
    "events": []
  },
  "lowering_chain": {
    "events": []
  },
  "provider_chain": {
    "events": [
      {
        "at": "t0",
        "provider_id": "openai-gpt4",
        "model_family": "",
        "model_name": "",
        "reason": "alias:llm"
      },
      {
        "at": "t0",
        "provider_id": "google",
        "model_family": "",
        "model_name": "",
        "reason": "alias:search"
      }
    ]
  },
  "final_outcome": "success",
  "canon_confidence": {
    "score": 1.0,
    "factors": [],
    "degradation_reasons": [],
    "confidence_model_version": "1.0.0"
  },
  "schema_version": "1.0.0"
}
```

### 14.10 Example DriftEventBundle

Canonical JSON of a clean drift report for `Flow@1.0` (no drift detected):

```json
{
  "drift_detected": false,
  "total_drifts": 0,
  "statistics": {
    "total_drifts": 0,
    "by_severity": {},
    "by_type": {},
    "by_category": {},
    "self_healing": 0,
    "requires_governance": 0,
    "governance_escalated": 0,
    "last_detection": null
  },
  "drift_events": [],
  "critical_drifts": []
}
```

#### 14.10.1 Example drift event (illustrative)

A single `DriftDetectionResult` for a drifted envelope (e.g. a schema hash mismatch):

```json
{
  "drift_id": "drift-0001",
  "timestamp": "t0",
  "subsystem": "schema",
  "metric_name": "envelope_metadata",
  "observed_value": "b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9",
  "expected_value": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
  "deviation": 1.0,
  "drift_type": "value_divergence",
  "severity": "error",
  "drift_category": "local",
  "context_id": "ctx-schema",
  "affected_nodes": [],
  "affected_partitions": [],
  "tolerance": 0.0,
  "tolerance_exceeded": true,
  "min_bound": null,
  "max_bound": null,
  "self_healing": false,
  "self_healing_action": "",
  "requires_governance": true,
  "governance_escalated": false,
  "governance_escalation_reason": "",
  "governance_policy_applied": "",
  "provenance_chain_id": "",
  "provenance_entry_id": "",
  "detector_hash": "c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0"
}
```

### 14.11 Example CLI Walkthroughs (full output)

#### 14.11.1 `chorais run --mode new`

```bash
$ chorais run flow.chord --mode new --envelope-out envelope.json
```

```json
{
  "envelope": {
    "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
    "run_id": "run-001",
    "scena_id": "Flow@1.0",
    "scena_name": "Flow",
    "scena_version": "1.0",
    "execution_mode": "new",
    "envelope_determinism_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
    "lineage_id": "7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c",
    "governance_posture": "default"
  },
  "validation": {
    "scena_id": "Flow@1.0",
    "status": "pass",
    "is_valid": true,
    "error_count": 0,
    "warning_count": 0
  },
  "diagnostics": {
    "scena_name": "Flow",
    "scena_version": "1.0",
    "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
    "envelope_mode": "new",
    "hydration_events": [],
    "validation_events": [],
    "envelope_events": [],
    "replay_events": [],
    "origins": {},
    "conflicts": [],
    "inheritance_traces": []
  },
  "drift": {
    "drift_detected": false,
    "total_drifts": 0,
    "statistics": {
      "total_drifts": 0,
      "by_severity": {},
      "by_type": {},
      "by_category": {},
      "self_healing": 0,
      "requires_governance": 0,
      "governance_escalated": 0,
      "last_detection": null
    },
    "drift_events": [],
    "critical_drifts": []
  },
  "replay_contract": {
    "replay_context": {},
    "replay_context_hash": "d9e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1",
    "replay_result": {},
    "replay_result_hash": "e0f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2",
    "provenance_bundle": {},
    "provenance_bundle_hash": "f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3",
    "equivalence_report": {
      "equivalent": true,
      "provenance_hash_equal": true,
      "original_provenance_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
      "replay_provenance_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
      "mismatches": []
    },
    "canon_confidence": {
      "score": 1.0,
      "confidence_model_version": "1.0.0",
      "factors": [],
      "degradation_reasons": []
    }
  }
}
```

#### 14.11.2 `chorais run --mode replay --envelope-in envelope.json`

```bash
$ chorais run flow.chord --mode replay --envelope-in envelope.json
```

Replay passes the Replay Eligibility Check, reconstructs the envelope deterministically,
and reuses identity/determinism/lineage/governance/provenance metadata. The output
`envelope.envelope_id` and `envelope.envelope_determinism_hash` are identical to the
original.

#### 14.11.3 `chorais debug --hydration`

```bash
$ chorais debug envelope.json --hydration
```

```json
{
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "scena_id": "Flow@1.0",
  "execution_mode": "new",
  "hydration": {
    "provider": []
  }
}
```

#### 14.11.4 `chorais trace --replay-events`

```bash
$ chorais trace envelope.json --replay-events
```

```json
{
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "scena_id": "Flow@1.0",
  "replay_events": []
}
```

#### 14.11.5 `chorais governance --drift`

```bash
$ chorais governance envelope.json runtime --drift
```

```json
{
  "envelope_id": "9f2c1a7e-4b3d-4c5e-8f6a-1d2e3f4a5b6c",
  "scena_id": "Flow@1.0",
  "drift": {
    "drift_detected": false,
    "total_drifts": 0,
    "statistics": {
      "total_drifts": 0,
      "by_severity": {},
      "by_type": {},
      "by_category": {},
      "self_healing": 0,
      "requires_governance": 0,
      "governance_escalated": 0,
      "last_detection": null
    },
    "drift_events": [],
    "critical_drifts": []
  }
}
```

#### 14.11.6 `chorais run --replay-golden-validate`

```bash
$ chorais run flow.chord --mode replay --envelope-in envelope.json --replay-golden-validate
```

```json
{
  "replay_golden": {
    "provenance_hash_parity": true,
    "original_provenance_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
    "replay_provenance_hash": "a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2c3d4e5f6a7b8",
    "mismatch_count": 0,
    "mismatches": [],
    "valid": true
  }
}
```

---

## 15. Documentation Sequence Sketch (MANDATORY)

```
DocumentationSequence:
1. Document Batch I overview
2. Document Runtime Hydration (I.1)
3. Document Execution Envelope (I.2)
4. Document Runtime Validation (I.3)
5. Document Runtime Diagnostics (I.4)
6. Document Runtime CLI Integration (I.5)
7. Document Replay Contract integration
8. Document Drift Detection Framework integration
9. Document determinism guarantees
10. Document provenance chain
11. Document governance envelope metadata
12. Document assembly handling
13. Produce examples library
14. Produce CLI walkthroughs
15. Finalize documentation bundle
```

---

## 16. Output Requirements

This document delivers:

- ✅ Full documentation bundle (Batch I overview, I.1–I.5, replay, drift, determinism,
  provenance, governance, assembly).
- ✅ Full examples library (scenas, RuntimeScena, ExecutionEnvelope,
  RuntimeValidationReport, RuntimeDiagnosticsBundle, ReplayContext, ReplayResult,
  ReplayEquivalenceReport, ProvenanceBundle, DriftEventBundle).
- ✅ Full CLI walkthroughs (run new, run replay, debug hydration, trace replay-events,
  governance drift, replay-golden-validate).
- ✅ Full replay documentation.
- ✅ Full drift documentation.
- ✅ Full determinism documentation.
- ✅ Full provenance documentation.
- ✅ Full assembly documentation.
- ✅ Documentation sequence sketch.

All outputs are stored in:

- **`HITL-3-BATCH-I-I.6-DOCUMENTATION-AND-EXAMPLES.md`**

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Batch J.0 (Governance Contract Compliance Audit).*
