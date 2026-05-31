# Runtime Replay Goldens

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.9.9
Status: Implemented

## Purpose
Replay goldens lock deterministic replay behavior as an execution-driven contract.

The suite validates deterministic replay across:
- provenance reconstruction
- replay result surfaces
- replay equivalence reports
- canon confidence scoring
- canonical serialization and hashing
- mismatch reporting
- concurrency replay stability

## Location
- Test module: tests/replay_golden/test_replay_goldens_x599.py
- Scenarios: tests/replay_golden/scenarios.py
- Utilities: tests/replay_golden/utils.py
- Fixtures: tests/replay_golden/fixtures/<case_name>/

## Fixture Contract
Each case fixture directory contains canonical JSON artifacts:
- provenance_bundle.json
- replay_result.json
- replay_equivalence.json
- canon_confidence.json
- provenance_hash.json

All fixture payloads are checked with deterministic JSON ordering and canonical hashing.

Replay-result fixture note:
- runtime-generated event-time fields are intentionally normalized to a sentinel value
  during fixture comparison so the golden suite validates structural determinism,
  replay semantics, and provenance stability rather than wall-clock sampling artifacts.

## Case Categories
Positive golden categories:
- baseline equivalence
- identity transitions
- operational retry/backoff/stasis replay
- provider rate-limit then permanent-failure replay
- restart/lowering under permission drift

Negative golden categories:
- identity event mutation
- provider outcome mutation
- operational sequence mutation
- restart/lowering mutation
- governance decision mutation

## Concurrency Determinism
The suite runs replay cases in parallel workers and asserts:
- all replay runs remain equivalent for positive cases
- per-case provenance hashes are identical across concurrent runs
- no concurrency-introduced nondeterminism appears in replay outcomes

## Provenance Hash Stability
For each case the suite verifies:
- hash_provenance_bundle(replay_provenance) equals fixture provenance hash
- canonical hash of serialized provenance fixture remains stable

Cross-version validation policy:
- run the same replay-golden suite in each supported Python version in CI.
- compare fixture hashes and replay-equivalence payloads for parity.

## Manual Golden Regeneration
Goldens are updated manually when intentional replay-contract changes are introduced.

Regeneration command:
- python -m tests.replay_golden.build_goldens

Validation command:
- pytest -q tests/replay_golden/test_replay_goldens_x599.py

Do not regenerate fixtures automatically in test execution.

## Mismatch Interpretation
When a negative scenario is run, replay must report deterministic mismatch evidence.
Primary diagnostics are in replay_equivalence.json:
- domain: mismatch domain
- description: deterministic mismatch explanation
- original_value / replay_value: canonical values used for comparison

Confidence impact is captured in canon_confidence.json via degradation reasons and final score.
