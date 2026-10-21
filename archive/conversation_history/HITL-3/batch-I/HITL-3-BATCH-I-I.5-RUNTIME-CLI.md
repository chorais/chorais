# HITL-3 Batch I Phase I.5: Runtime CLI Integration Layer

## Overview

Phase I.5 exposes the Batch I runtime pipeline through the Chorais CLI. It is the
final consumer of the transformation:

```
ScenaEffectiveIR → RuntimeScena (I.1) → ExecutionEnvelope (I.2)
                → RuntimeValidationReport (I.3) → RuntimeDiagnosticsBundle (I.4)
                → CLI (I.5)
```

The CLI layer is **replay-aware** and **drift-aware**. It distinguishes first-time
execution (`--mode new`) from deterministic reconstruction (`--mode replay`), and it
surfaces drift events through the existing Drift Detection Framework.

This document records the design. The implementation lives in
`chorais/cli/runtime_cli.py` and is wired into `chorais/cli/main.py`.

---

## 1. CLI Integration Scope

Runtime CLI integration applies to the following commands:

| Command | Purpose |
|---------|---------|
| `chorais run` | Hydrate → envelope → validate → diagnostics → execute (new) / reconstruct (replay) |
| `chorais debug` | Show hydration, validation, envelope, replay, and drift logs |
| `chorais trace` | Show hydration, validation, envelope, replay, and drift events |
| `chorais governance` | Show governance metadata, governance validation logs, governance drift events |

The existing `run`, `debug`, `trace`, and `governance` commands are **extended**, not
replaced. The Batch I runtime pipeline is exposed as an additional path within each.

---

## 2. CLI Command Specifications

### 2.1 `chorais run <file.chord | envelope.json>`

Flags:

- `--mode {new|replay}` — execution mode (default `new`).
- `--envelope-in <path>` — lineage envelope required for replay.
- `--envelope-out <path>` — save the produced ExecutionEnvelope (canonical JSON).
- `--output-format {json|yaml|text}` — global flag (already defined).
- `--no-color` — global flag (already defined).
- `--replay-golden-validate` — run replay-golden validation and surface the report.

Rules:

- `mode=new` requires a scena source file.
- `mode=replay` requires `--envelope-in` and must pass the Replay Eligibility Check.
- Deterministic output is required in all modes.

### 2.2 `chorais debug <envelope.json>`

Flags:

- `--hydration` — show hydration logs.
- `--validation` — show validation logs.
- `--envelope` — show envelope logs.
- `--replay` — show replay reconstruction logs.
- `--drift` — show drift detection logs.

Output: structured logs.

### 2.3 `chorais trace <envelope.json>`

Flags:

- `--hydration-events` — show hydration events.
- `--validation-events` — show validation events.
- `--envelope-events` — show envelope events.
- `--replay-events` — show replay events.
- `--drift-events` — show drift events.

Output: structured events.

### 2.4 `chorais governance <envelope.json>`

Flags:

- `--posture` — show governance posture.
- `--requirements` — show governance requirements.
- `--forbids` — show governance forbids.
- `--compatibility` — show governance compatibility.
- `--drift` — show governance drift events.

Output: governance metadata and drift events.

---

## 3. CLI Output Schemas

The CLI produces canonical JSON for the following structures:

1. **ExecutionEnvelope** — `to_canonical_dict()` from Phase I.2.
2. **RuntimeDiagnosticsBundle** — hydration/validation/envelope/replay logs and events.
3. **RuntimeValidationReport** — `to_canonical_dict()` from Phase I.3.
4. **ReplayContext** — replay reconstruction context.
5. **ReplayResult** — replay execution result.
6. **ReplayEquivalenceReport** — equivalence + canon confidence.
7. **ProvenanceBundle** — provenance chains.
8. **DriftEvent** — drift detection result.

All schemas use canonical JSON (sorted keys, `,`/`:` separators) and preserve
determinism, lineage, provenance, governance, and drift metadata.

---

## 4. Deterministic Output Rules

- Deterministic JSON/YAML/text output.
- Deterministic ordering of logs and events.
- Deterministic replay reconstruction output.
- Canonical JSON serialization: sorted keys, separators `,` and `:`.
- UTC timestamps: `YYYY-MM-DDTHH:MM:SSZ`.
- Floats normalized to 6 decimals.
- Explicit null preservation.
- Enum serialization by value.
- Hashing: SHA-256 over canonical JSON bytes.

---

## 5. Replay Eligibility Check (MANDATORY)

Replay mode MUST NOT run unless the envelope passes all eligibility checks.

Replay requires:

- `envelope_id`
- scena identity metadata (`scena_name`, `scena_version`)
- determinism metadata (7 hashes)
- lineage metadata (`lineage_id`, `lineage_chain`)
- governance metadata (`governance_posture`, requirements, forbids, compatibility)
- provenance metadata (`origins`, `conflicts`, `inheritance_traces`)
- hydration logs
- validation logs
- canonical serialization compatibility
- schema version compatibility

Replay MUST reject envelopes that are:

- partial
- failed
- missing metadata
- missing lineage
- missing determinism
- missing governance metadata
- missing provenance
- missing hydration logs
- missing validation logs
- drifted
- schema-incompatible

Replay MUST NOT regenerate identity, determinism, lineage, governance, provenance,
conflicts, or inheritance traces. Replay MUST re-hydrate only ephemeral runtime
objects (providers, persona, safety, resources).

---

## 6. Replay Drift Detection (MANDATORY)

Replay validates drift using the Drift Detection Framework
(`chorais/runtime/drift_detection_framework.py`):

Detectors:

- Schema Drift Detector
- Routing Drift Detector
- Certification Drift Detector
- Provenance Drift Detector
- Fastlane Cache Drift Detector
- Distributed Consistency Drift Detector
- Stability Envelope Drift Detector

Drift events surface through:

- `chorais debug --drift`
- `chorais trace --drift-events`
- `chorais governance --drift`

Replay rejects envelopes with schema, routing, certification, provenance,
distributed-consistency, or stability-envelope drift.

---

## 7. Replay Contract Integration (MANDATORY)

Replay integrates the Replay Contract (`chorais/runtime/replay_contract.py`,
`chorais/runtime/canon_confidence.py`):

- `ReplayContext`
- `ReplayResult`
- `ReplayEquivalenceReport`
- `ReplayMismatch` / `ReplayMismatchDomain`
- `ProvenanceBundle`
- `CanonConfidenceScore`
- canonical serialization and hashing
- deterministic operational simulation
- deterministic provider simulation
- identity-aware replay
- restart replay
- scena-lowering replay
- permission drift replay
- replay equivalence rules
- replay mismatch reporting
- replay confidence scoring

Replay surfaces provenance hash equality, mismatch domains, confidence degradation,
and replay equivalence status.

---

## 8. Replay Goldens Integration (MANDATORY)

The CLI supports replay-golden validation:

- provenance reconstruction
- replay result surfaces
- replay equivalence reports
- canon confidence scoring
- mismatch reporting
- canonical serialization
- canonical hashing
- concurrency determinism

CLI exposes `--replay-golden-validate`, deterministic mismatch reports, and
provenance hash parity.

---

## 9. CLI Sequence Sketch (MANDATORY)

```
CLISequence:
1. User invokes CLI command
2. CLI loads scena or envelope
3. CLI determines mode (new or replay)
4. If replay:
   4.1 Run Replay Eligibility Check
   4.2 Run Drift Detection
   4.3 Reject if drift or missing metadata
5. Invoke hydration pipeline (I.1)
6. Invoke envelope pipeline (I.2)
7. Invoke validation pipeline (I.3)
8. Invoke diagnostics pipeline (I.4)
9. If replay:
   9.1 Reconstruct identity
   9.2 Reconstruct provenance
   9.3 Run deterministic operational simulation
   9.4 Run deterministic provider simulation
   9.5 Build ReplayResult
   9.6 Build ReplayEquivalenceReport
   9.7 Compute CanonConfidenceScore
10. Format output deterministically
11. Print output according to flags
```

---

## 10. Assembly CLI Handling (Deviation Awareness)

Batch H deviation: assembly inheritance is declared but unresolved; no `AssemblyMerger`
exists. The CLI:

- accepts assemblies,
- hydrates assemblies as-is,
- validates assemblies as-is,
- shows assembly envelope metadata,
- does NOT attempt assembly inheritance resolution.

---

## 11. Output Requirements

- CLI command specifications
- CLI flag definitions
- CLI output schemas
- deterministic output rules
- replay eligibility rules
- replay drift detection rules
- replay contract integration rules
- replay goldens integration rules
- CLI sequence sketch
- assembly CLI constraints

---

## 12. Success Criteria

- `chorais run` hydrates, envelopes, validates, and collects diagnostics.
- `chorais run --mode replay` reconstructs deterministically and passes eligibility.
- `chorais debug/trace/governance` surface runtime logs, events, and governance.
- Replay eligibility rejects partial/failed/drifted envelopes.
- Drift detection integrates the 7 detectors.
- Replay Contract structures surface deterministically.
- Deterministic canonical JSON/YAML/text output.
- Assembly handling is as-is (no inheritance resolution).

---

## 13. Batch I.5 Constraints (Do Not Violate)

1. Do not modify H-series or I.1–I.4 semantics.
2. Do not introduce concurrency (reserved for Batch J).
3. Do not introduce persona grammar changes (reserved for Batch K).
4. Do not resolve assembly inheritance.
5. Preserve determinism (canonical JSON, SHA-256 hashing).
6. Replay must not regenerate identity/determinism/lineage/governance/provenance.
7. Extend existing CLI commands; do not replace them.

---

## 14. Next Action (Phase I.6)

Proceed to **Phase I.6 (Documentation & Examples)**: runtime hydration docs,
execution envelope docs, CLI usage docs, and example scenas/envelopes.
