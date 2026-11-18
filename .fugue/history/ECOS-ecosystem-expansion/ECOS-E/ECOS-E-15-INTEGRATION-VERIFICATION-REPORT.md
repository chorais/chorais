# ECOS-E:15 Integration Verification Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

Integration behaviour across Boundary, Identity, Persistence, Recovery,
Replay, Capability Runtime and Provider Resolution remains consistent:
**181 passed** across `tests/memory`, `tests/replay_golden`,
`tests/mvp/memory` and `tests/fastlane/x1011` (plus 25 subtests); **699
passed** in the memory-scoped unit corpus; **337 passed** across the golden
corpus (including the end-to-end CLI Mode B provider path, executed for
real after this tranche's repair). No integration regression exists.

## Verification matrix (INT-1 … INT-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| INT-1 | Boundary integration verified | Boundary-owned promotion/persistence/recovery/replay paths pass | 4 | `tests/memory` (158), `tests/unit -k memory` (699) |
| INT-2 | Identity integration verified | Identity carriage holds across write/persist/recover/replay surfaces | 4 | `tests/replay_golden` (5 + 25 subtests), E:11 sequence re-executed |
| INT-3 | Persistence integration verified | FilePersistent reference provider persistence/recovery paths pass | 4 | `tests/memory`, replay golden corpus |
| INT-4 | Capability-runtime integration verified | Negotiation→selection→resolution→consumption chain passes under integration conditions | 4 | `tests/unit -k memory` capability suites; ECOS-D:5 real-wired CLI provider path (10 passed) |
| INT-5 | Integration report produced | This report | 4 | — |

## Cross-cutting observation

The CLI Mode B golden repair (authority-directed within E:15) exercised the
full delegated provider chain — transport construction, loud resolution
gates, provider registry resolution, X.9 gate, backend invocation, response
interpretation — proving the capability runtime integrates with the CLI
handler surface end-to-end. The provider-path output contract asserted by
the goldens now matches the ECOS-D:5 real-wired contract
(`outputs["output"]` + `outputs["provider"]["provider_name"/"model_name"]`).

## Recorded observation (routed, not remediated)

`handle_cognition_file_run` carries `--provider` as an execution parameter
but constructs no provider transport: the file path silently runs the
deterministic in-process path even when `--provider` is supplied. No loud
gate exists on this surface. Recorded as a finding (see Findings Report)
and routed; no runtime change was made in E:15 (verification scope).
