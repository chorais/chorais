# ECOS-E:15 Golden Test Assessment Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

The golden corpus now executes fully green: **337 passed + 14 subtests**
(previously 329 passed / 7 failed). All seven failures were pre-existing
CLI Mode B golden drift, remediated in this tranche under explicit user
direction ("Add fix 1 and 2 to the tests"): the golden harness was aligned
with the loud-resolution contract introduced by the M-S9 family and the
ECOS-D:5 provider-path execution reality. One new loud-model-resolution
gate test was added, strengthening the corpus. No production code changed.

## Verification matrix (GLD-1 … GLD-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| GLD-1 | Golden tests executed | `tests/golden`: 337 passed, 14 subtests, 0 failed | 5 | Recorded execution evidence, 2026-11-06 |
| GLD-2 | Golden outputs reviewed | Drift root-caused: two loud-resolution gates (model required; provider registry availability) post-date the golden harness | 4 | `chorais/cli/provider_transport.py::build_cli_provider_transport` |
| GLD-3 | Obsolete goldens identified | `selected_persona_id` assertions on the provider-backed path were obsolete; replaced with the ECOS-D:5 real-wired provider-path contract | 4 | s5/s7/s8 golden repairs |
| GLD-4 | Assertion quality reviewed | New `TestLoudModelResolution` gate test pins exit code, error code, message content, exception type and severity | 5 | s7 golden addition |
| GLD-5 | Golden assessment produced | This report | 4 | — |

## Remediation record (authority-directed)

1. **Fix 1 — loud model gate satisfied**: `_run_args` (and, for contract
   consistency, `_file_args`) now carry `model="mock-model"` so the
   non-empty-model precondition holds on the happy paths.
2. **Fix 2 — loud model gate verified**: `TestLoudModelResolution` in the
   s7 golden asserts the pinned failure envelope for an empty `--model`:
   exit code 1, `error_code == "runtime.execution.invocation_failed"`,
   "requires a model" / "pass --model" in the message,
   `metadata.exception_type == "ValueError"`, `severity == "error"`.
3. **Fix 3 — provider registry availability gate satisfied (completion of
   the directed repair)**: the golden `_DelegationHub` now exposes the
   runtime providers registry surface — a deterministic
   `ProviderBackend`-conforming backend behind a registry stub satisfying
   both the availability gate (`ProviderContext._provider_names` via
   `list_providers`) and backend resolution (`invoke_provider` via
   `get`/`get_capabilities`). This mirrors the S3 golden harness precedent
   and the ECOS-D:5 real-wired shape.
4. **Fix 4 — provider-path output contract realigned**: provider-backed
   happy-path assertions now pin the delegated provider response contract
   (`outputs["output"]` deterministic backend transformation +
   `outputs["provider"]["provider_name"/"model_name"]`) instead of the
   deterministic-path `selected_persona_id` field.

## Validity determination

Post-repair, golden outputs represent intended system behaviour: the
deterministic in-process path remains byte-identical on its own surface
(file path), and the provider path asserts its own honest contract. The
golden corpus is **current**; no golden remains obsolete or weakly asserted.
