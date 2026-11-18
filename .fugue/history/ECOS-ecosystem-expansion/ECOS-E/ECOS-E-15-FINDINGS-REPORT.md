# ECOS-E:15 Findings Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

ECOS-E:15 executed as the final validation tranche: full corpus
re-execution, cohesion review, golden-drift remediation (under explicit
authority direction), evidence-quality assessment and readiness scoring.
The programme is **Ready With Findings** (weighted readiness 79.0). All
findings below are explicit, tracked and routed; none is silently carried.

## Execution evidence (2026-11-06)

| Surface | Result |
|---|---|
| `tests/memory` + `tests/replay_golden` + `tests/mvp/memory` + `tests/fastlane/x1011` | 181 passed, 25 subtests |
| `tests/unit -k memory` | 699 passed, 34 subtests |
| `tests/dark` | 324 passed |
| `tests/golden` | 337 passed, 14 subtests (was 329 passed / 7 failed) |
| `tests/unit/test_ecosd5_provider_transport_real_wired.py` | 10 passed |

## INV-E15-1 — CLI Mode B golden drift (REMEDIATED)

Seven goldens failed pre-tranche: two loud-resolution gates (non-empty
model; provider registry availability) post-dated the golden harness, and
provider-path assertions predated the delegated provider contract.
Remediated under authority direction ("Add fix 1 and 2 to the tests") and
completed to full green: model carriage in run args; new
`TestLoudModelResolution` gate test; providers-registry stub + deterministic
`ProviderBackend`-conforming backend in the golden harness (S3 precedent);
provider-path output contract realigned to the ECOS-D:5 real-wired shape.
Test-only change; no production code modified. **Status: CLOSED.**

## INV-E15-2 — File-path provider carriage (ROUTED)

`handle_cognition_file_run` carries `--provider` as an execution parameter
but constructs no provider transport: `cognition run <file> --provider …`
silently executes the deterministic path with no loud gate. Recorded as a
runtime-alignment item for a future hardening pass; no runtime change was
made in E:15 (verification scope). **Status: ROUTED.**

## INV-E15-3 — Corpus cohesion inventory (RECORDED)

- Dead test: `assert True # Placeholder`
  (`tests/unit/cognition/memory/test_memory_compliance_tags.py:123`).
- Tautological assertion: `assert result in (True, False)`
  (trust-audit alignment test).
- Import-time localhost probes in `test_ecose8a`/`test_ecose8b`
  (nondeterminism vector).
- `tmp_root()` mkdtemp leak in capability-runtime tests.
- Timing assertions in fastlane x13 (environment-sensitive).
- Four independent copies of the replay-survivability sequence.
- Intra-file redundancy in `test_trust_audit_alignment.py`.
- "fiass" typos in three test names.
**Status: RECORDED — implementation inventory (test-hygiene hardening).**

## INV-E15-4 — Harness tooling gaps (ROUTED)

- `ruff` not installed in the project venv → `make lint` inoperable there.
- Committed canon-status record stale (~57 days; commit and count drift);
  `scripts/generate_canon_status.py --verify-log` fails. Regeneration
  (`make canon-status`) required before the next committing activity; not
  performed in E:15 (governance-record scope). **Status: ROUTED.**

## INV-E15-5 — Verification posture confirmed

E:11 replay-survivability, E:13 capability-runtime and E:14 alignment
conclusions all re-confirmed under re-execution. No architectural discovery
remains; no ADR action required (see ADR Impact Assessment).

## Readiness summary

Weighted readiness **79.0 / 100** — **Ready With Findings** (see
Operational Readiness Assessment). Programme objectives are achieved; the
findings above are hardening and tooling items, none blocking closure.
