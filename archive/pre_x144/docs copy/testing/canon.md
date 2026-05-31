# Canon Confidence & CI Target (X.4.11.7)

## What is Canon Confidence?

**Canon Confidence** is the single authoritative health check for the X.4 runtime branch. It answers the question:

> **Is the canonical fixture library, full-pipeline integration suite, and critical orchestrator logic all green and consistent?**

Canon Confidence aggregates three test groups:

1. **Canonical Fixtures** (`tests/fixtures/test_*.py`)
   - All canonical fixture libraries (signals, scenarios, outputs, snapshots, error shapes, etc.)
   - Ensures the X.4.10.x fixture canon is intact and self-validating

2. **Full-Pipeline Suite** (`tests/full_pipeline/test_*.py`)
   - All integration scenarios (X.4.9.x + X.4.11.x)
   - Ensures replay, orchestration, and cross-validation work end-to-end

3. **Critical Unit Tests** (hardcoded critical suites)
   - Core orchestrator logic (`test_orchestrator_*`)
   - Registry architecture (`test_registry_*`, `test_canonical_*`)
   - Ensures runtime foundations never regress

### Canon Confidence States

| State | Meaning | Action |
|-------|---------|--------|
| **PASS** | All three groups green, 0 failures | Branch is healthy; proceed with normal work |
| **FAIL** | Any group has failures | Fix the failing suite before proceeding |

## Running Canon Confidence Locally

The `make canon-check` target runs the canon confidence check and reports status:

```bash
make canon-check
```

## Canonicalisation Regression Gate (X.5.3.7)

Canonicalisation has its own governance-controlled regression gate.

Run locally:

```bash
python -m pytest -q \
  tests/scena/canonicalisation/test_canonicalisation_regression_x5370.py \
  tests/scena/canonicalisation/test_drift_prevention_hardening_x5311.py \
  tests/scena/canonicalisation/test_ordering_policy_x5390.py \
  tests/scena/canonicalisation/test_metadata_decision_trace_x5380.py
```

Golden snapshots are stored under:

- `tests/fixtures/scena/canonicalisation/snapshots/`

If canonical behaviour intentionally changes, update snapshots in one PR with:

- explicit GC approval
- schema/version governance annotation
- full matrix pass evidence

CI matrix workflow:

- `.github/workflows/canonicalisation-regression-x537.yml`
- OS matrix: Linux/macOS/Windows
- Python matrix: 3.10/3.11/3.12

Output:

```
================================================================================
CANON CONFIDENCE CHECK
================================================================================

Canon Confidence: PASS - NNN tests, 0 failures (fixtures + full-pipeline + critical units)

Test Suite Status:
  - Canon Fixtures:     NNN tests, PASS ✓
  - Full-Pipeline:      NNN tests, PASS ✓
  - Critical Units:      NN tests, PASS ✓
  - Overall Discovery: NNNN tests, PASS ✓

Timestamp: YYYY-MM-DD HH:MM TZ

================================================================================
```

If any group fails, you'll see:

```
❌ CANON CONFIDENCE FAILED

Failed suite: <name>
  Failing tests: test_name_1, test_name_2, ...

```

## Canon Test Set Definition

### Canonical Fixtures

All test files under `tests/fixtures/test_*.py`:

- `test_canonical_signals_x4101.py` — signal canon
- `test_canonical_scenarios_x4102.py` — scenario canon
- `test_canonical_mocks_x4103.py` — mock outputs
- `test_canonical_metadata_x4104.py` — metadata schemas
- `test_canonical_errors_x4105.py` — error shapes
- `test_canonical_transitions_x4106.py` — persona/cluster transitions
- `test_canonical_multi_turn_x4107.py` — multi-turn fixtures
- `test_canonical_custom_stages_x4108.py` — custom stage fixtures
- `test_canonical_long_pipeline_x4109.py` — long-pipeline (20/50 stage) fixtures
- `test_canonical_metadata_volume_x4110.py` — large metadata blobs
- `test_canonical_error_storm_x4111.py` — error-storm injection patterns
- `test_canonical_expected_outputs_x4112.py` — expected output canon
- `test_canonical_replay_snapshots_x4113.py` — replay snapshot canon
- `test_long_pipeline_snapshot_schema_v11_x4115.py` — v1.1 replay schema
- `test_canonical_replay_assertions_x4116.py` — replay assertion surface

### Full-Pipeline Suite

All test files under `tests/full_pipeline/test_*.py`:

- `test_single_turn_happy_path_x491.py` — baseline single-turn scenario
- `test_multi_turn_memory_persona_x492.py` — multi-turn with memory
- `test_safety_blocked_pipeline_x493.py` — safety halting
- `test_governor_blocked_pipeline_x494.py` — governor halting
- `test_provider_failure_halt_vs_continue_x495.py` — provider error modes
- `test_memory_failure_halt_vs_continue_x496.py` — memory error modes
- `test_persona_cluster_transitions_x497.py` — persona/cluster state management
- `test_custom_stage_integration_x498.py` — custom stage execution
- `test_deterministic_replay_x499.py` — replay determinism

And X.4.11 enforcement suites:

- `test_canonical_replay_assertions_x4111.py` — replay assertion helpers
- `test_canonical_replay_independence_x4114.py` — replay oracle decoupling
- `test_canonical_replay_assertions_x4116.py` — centralised assertion surface
- `test_full_pipeline_harness_x490.py` — pipeline test harness
- `test_full_pipeline_regression_suite_x4914.py` — combined scenario regression
- And others as needed

### Critical Unit Tests

Hardcoded set (see `scripts/generate_canon_status.py`):

- `tests.unit.test_orchestrator_cross_subsystem_progression_x486`
- `tests.unit.test_canonical_persona_cluster_failure_x4112`
- `tests.unit.test_identity_state_isolation_x4112`
- `tests.unit.test_persona_cluster_ordering_independence_x4112`
- `tests.full_pipeline.test_deterministic_replay_x499`
- `tests.full_pipeline.test_canonical_replay_assertions_x4111`

## CI Integration

### GitHub Actions (Example)

Add a job to your CI pipeline:

```yaml
canon-check:
  name: Canon Confidence Check
  runs-on: ubuntu-latest
  steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.12'
    - name: Install dependencies
      run: pip install -r requirements.txt
    - name: Run Canon Confidence Check
      run: make canon-check
    - name: Report Status
      if: success()
      run: echo "✓ Canon Confidence: PASS"
    - name: Report Failure
      if: failure()
      run: |
        echo "✗ Canon Confidence: FAIL"
        exit 1
```

Mark this job as **required** for merges into main branches containing X.4 work.

## Updating Session Log

The canon status is automatically embedded in the session log under:

```
## Current Branch Verification (Auto-Generated)
```

This block is updated whenever `make canon-status` is run (which is called as part of the build/test flow). The embedded status includes:

- Timestamp (UTC and local)
- Commit hash
- Per-group test counts and pass/fail status
- Canon Confidence message
- Machine-readable JSON payload for tooling

Example:

```markdown
## Current Branch Verification (Auto-Generated)

- Timestamp: 2026-04-02 22:56 BST
- Commit: a1b2c3d
- Test Discovery: 2259 run, 0 failures, 2 skipped
- Canon Fixtures: 100% passing
- Full-Pipeline Suite: 100% passing
- Critical Unit Tests: 100% passing

Canon Confidence: PASS - 2259 tests, 0 failures (fixtures + full-pipeline + critical units)
<!-- BEGIN CURRENT BRANCH VERIFICATION ... END CURRENT BRANCH VERIFICATION -->
```

## Preventing Canon Breakage

1. **Before committing**, run:
   ```bash
   make canon-check
   ```

2. **If it fails**, the error message will identify which suite broke:
   ```
   ❌ CANON CONFIDENCE FAILED
   
   Failed suite: Full-Pipeline Suite
     Failing tests: test_name_1, test_name_2, ...
   ```

3. **Fix the failing test(s)** in the identified suite, then re-run `make canon-check`.

4. **If you intentionally change canon-affecting behavior**, update:
   - Canonical fixture(s) in `tests/fixtures/canonical_*.py`
   - Expected outputs or snapshot canons
   - Session log (via `make canon-status`)

5. **Never push to the main X.4 branch** until `make canon-check` is green.

## Troubleshooting

### "Canon Confidence: FAIL"

1. **Read the error**: Which suite failed? (Fixtures, Full-Pipeline, or Critical Units?)
2. **Run the failing suite** in isolation:
   ```bash
   # Example: If Full-Pipeline failed
   python -m unittest discover -s tests/full_pipeline -p 'test_*.py' -v
   ```
3. **Fix the failing tests** (usually test logic, rarely the canon itself).
4. **If canon must change**, update the canonical fixture(s) and re-run `make canon-check`.

### "Session log out of sync"

If the embedded status in the session log is stale relative to the actual canon:

```bash
make canon-status
```

This regenerates the **Current Branch Verification** block and ensures the session log is truthful. Then re-run `make canon-check` to verify.

### "Test is flaky"

If a test is passing/failing inconsistently:

- Run it multiple times locally to confirm flakiness
- Check for timing dependencies, random UUIDs, or environment assumptions
- Move flaky logic out of the canon test set (or fix the logic)
- Canon tests must be 100% deterministic by design

## See Also

- [X.4.11 Canon Enforcement & Replay Confidence](../testing/replay.md)
- [X.4.10 Canonical Test Data & Fixtures](../testing/fixtures.md)
- [X.4 Runtime Integration Branch Testing](../testing/README.md)
