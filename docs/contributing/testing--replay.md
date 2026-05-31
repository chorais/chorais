# Restored from Fugue Archive

Category: [Contributing](README.md)
Related: [For Contributors](../for-contributors.md) | [ADRs](../adr/README.md)

Source: archive/fugue_docs/testing/replay.md

# Replay Oracle Validation (X.4.11.4)

## Why Dual-Oracle Validation Exists

Replay validation now uses two independent oracle surfaces:

- Expected-output canon in `tests/fixtures/canonical_expected_outputs.py`
- Replay snapshot canon in `tests/fixtures/canonical_replay_snapshots.py`, sourced from `tests/fixtures/canonical_replay_independent.py`

This prevents a shared bug from being silently accepted by both surfaces.

## Replay Snapshots vs Expected Outputs

Expected outputs define scenario-level semantic outcomes:

- decision
- final output
- persona/cluster projection
- canonical stage fixture map

Replay snapshots define deterministic replay artifacts:

- schema version and top-level ordering
- stage-level output/metadata payload structure
- memory projection
- deterministic serialization shape

Expected outputs and replay snapshots must agree semantically, but one is not generated from the other.

## Cross-Validation Flow

`tests/full_pipeline/test_replay_oracle_cross_validation_x4114.py` enforces four comparisons:

1. runtime vs expected outputs
2. runtime vs replay snapshots
3. expected outputs vs replay snapshots
4. replay snapshots vs independent replay fixtures

`tests/meta/test_replay_oracle_independence_x4114.py` enforces import independence and blocks circular coupling.

## Safe Update Procedure

When behavior changes intentionally:

1. Update runtime behavior first.
2. Update expected outputs to match intended semantics.
3. Update independent replay fixtures to match intended replay shape.
4. Confirm canonical replay snapshots stay aligned with independent fixtures.
5. Run cross-validation and meta independence tests.

Never derive replay fixture updates from expected-output module imports.

## Safe Update Procedure

When behavior changes intentionally:

1. Update runtime behavior first.
2. Update expected outputs to match intended semantics.
3. Update independent replay fixtures to match intended replay shape.
4. Confirm canonical replay snapshots stay aligned with independent fixtures.
5. Run cross-validation and meta independence tests.

Never derive replay fixture updates from expected-output module imports.

## Canonical Assertion Helpers (X.4.11.6)

All full-pipeline tests must use canonical assertion helpers from `tests/full_pipeline/assertions.py`:

### `assert_replay_snapshot_equal(actual, expected_key)`

Validates that a runtime snapshot equals the canonical replay snapshot.

```python
from tests.full_pipeline.assertions import assert_replay_snapshot_equal

# After orchestration run:
assert_replay_snapshot_equal(run, "happy_path")
assert_replay_snapshot_equal([run1, run2], "multi_turn")
```

Emits high-resolution diagnostics on mismatch:
- field-level diffs (decision, persona, cluster, memory, final_output)
- stage-level diffs with indexed/v1.1 diagnostics
- unified diff for structural comparison

### `assert_replay_snapshot_schema_valid(snapshot)`

Validates snapshot structure, ordering, and versioning.

```python
from tests.full_pipeline.assertions import assert_replay_snapshot_schema_valid

snapshot = extract_replay(run)
assert_replay_snapshot_schema_valid(snapshot)
```

Checks:
- schema version (v1.0 or v1.1)
- top-level key ordering
- stage ordering (v1.0 plain keys, v1.1 indexed keys)
- stage_sequence alignment (v1.1 only)
- metadata shape compliance

### `assert_replay_snapshot_matches_expected_output(snapshot, expected_key)`

Cross-validates snapshot against expected-output canon.

```python
from tests.full_pipeline.assertions import assert_replay_snapshot_matches_expected_output

snapshot = extract_replay(run)
assert_replay_snapshot_matches_expected_output(snapshot, "happy_path")
```

Verifies:
- decision matches
- persona/cluster projection matches
- stage sequence matches
- final output shape matches

### `normalize_replay_snapshot(snapshot)`

Deterministically normalizes v1.0 and v1.1 snapshots to canonical form.

```python
from tests.full_pipeline.assertions import normalize_replay_snapshot

normalized = normalize_replay_snapshot(actual_snapshot)
expected = normalize_replay_snapshot(REPLAY_SNAPSHOTS["happy_path"])
assert normalized == expected
```

Handles:
- top-level key ordering
- stage ordering (v1.0 plain keys, v1.1 indexed + stage_sequence)
- metadata ordering
- error shape normalization

### `normalize_error_shape(error)`

Normalizes error dicts to canonical shape (`{type, message, metadata}`).

```python
from tests.full_pipeline.assertions import normalize_error_shape

normalized_error = normalize_error_shape(error_from_stage)
assert normalized_error == expected_error_shape
```

### `iter_stages(snapshot)`

Unified iterator for v1.0 and v1.1 snapshots, yielding (stage_name, stage_data) tuples in execution order.

```python
from tests.fixtures.canonical_replay_snapshots import iter_stages

for stage_name, stage_data in iter_stages(snapshot):
    output = stage_data.get("output")
    metadata = stage_data.get("metadata")
    # Process stage...
```

## Replay Schema Versions

### v1.0 (Plain Stage Keys)

Default schema for single-threaded or short pipelines.

Top-level structure:
```python
{
    "version": "1.0",
    "decision": "success|halt|continue",
    "final_output": str | dict,
    "persona": str,
    "cluster": str,
    "memory": [{key: str, value: str}, ...],
    "stages": {
        "ingress": {output: ..., metadata: {}},
        "provider": {output: ..., metadata: {}},
        ...
    }
}
```

Stage keys are plain strings (stage type names). No `stage_sequence` field.

### v1.1 (Indexed Stage Keys + Sequence)

Schema for long pipelines or multi-parallel stages.

Top-level structure:
```python
{
    "version": "1.1",
    "decision": "success|halt|continue",
    "final_output": str | dict,
    "persona": str,
    "cluster": str,
    "memory": [{key: str, value: str}, ...],
    "stages": {
        "00:ingress": {output: ..., metadata: {}},
        "01:safety": {output: ..., metadata: {}},
        "02:provider": {output: ..., metadata: {}},
        ...
    },
    "stage_sequence": ["ingress", "safety", "provider", ...]
}
```

Stage keys are indexed (`NN:stage_name`), where NN is zero-padded 2-digit index. `stage_sequence` lists stage names in execution order, matching stage key suffixes.

### Migration Rules

- Use v1.0 for scenarios with 1–10 stages and no index collisions.
- Use v1.1 for long pipelines (20+ stages) or scenarios with stage type repetition.
- Helpers automatically detect schema version from snapshot structure and enforce version-specific constraints.

## Preventing Drift (X.4.11.6)

Guard test `tests/meta/test_no_local_replay_assertions_x4116.py` scans the full-pipeline suite for forbidden patterns:

- `def _serialize` — local serializers
- `snapshot1 = {` — local snapshot construction
- `json.dumps(snapshot` — manual JSON serialization
- `assert snapshot ==` — inline snapshot comparison

All replay assertions must go through canonical helpers in `tests/full_pipeline/assertions.py`.

## Interpreting Mismatch Diagnostics

Cross-validation failures report:

- scenario
- disagreeing surface pair
- first mismatched field path
- expected vs actual values
- suggested fix target

Suggested fix labels indicate likely ownership:

- "fix runtime logic" for runtime defects
- "update expected output canon" for semantic oracle drift
- "update canonical replay snapshot" for replay shape drift
- "update independent fixture" when the independent oracle is stale
