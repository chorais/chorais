# CL-D3 — Regression and Preservation Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01 (§11 CL-D3)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Workstream:** WS-3
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-15 · **Implementation authority:** NONE

## 1. Regression assessment (2026-12-15 battery, read-only execution)

| Suite | Result | Notes |
|---|---|---|
| Full unit regression | **10,541 passed / 12 skipped / 0 failed** | Exact match to the accepted hardening baseline |
| Chord sanity (`scripts/chord-sanity-all`) | **141/141** | Green |
| XM8 lockdown | **18 failed / 3 passed / 385 subtests** | All 18 failing paths individually attributed; **zero unexplained drift** |
| CLI parity matrix (CP-01..CP-12, both canonical CLIs) | **18 tests passing** | Includes `.chord` fixture execution through each CLI |
| System Probe end-to-end (SP-H4-01..05) | **6 tests passing** | Simple, transformed, join, governance-refusal and missing-output scenarios |
| WS3-A/B/C/D conformance (13 modules) | **238 passed / 46 subtests** | Green |
| Integrated journey (`tests/unit/test_ws3d_integrated_journey_h2.py`) | **18 tests passing** | 14 DIRECT / 2 COMPOSED preserved |
| Dark-pipeline tests | **766 passed / 0 failed** | Green |
| Golden tests | **731 passed / 1 failed** | Single failure = `tests/verification/test_registry_golden.py::test_persona_short_and_namespaced_forms_resolve_to_same_identity` — ledgered accepted-as-drift in `chord-test-all-failures.json`, owned by **RC-WS3C-3** (maintenance/test-estate triage). NOT a WS-3 regression |
| `-k`-filtered legacy population | 18+6 legacy failures | HITL-3 M/N, admission pipeline, roundtrip G26 — the same pre-existing ledgered population, outside WS-3 scope |

**Conclusion:** regression posture is GREEN for WS-3 preservation purposes. Every failure in the full estate is either zero, attributed-and-accepted (RC-WS3C-3 population), or an XM8 lockdown attribution (which is the lockdown doing its job: expected drift entries reconciled by exact path and digest).

## 2. Preservation assessment — XM8 (commission §9)

The preservation state distinguishes the three phases required by commission §9:

| Phase | State | Evidence |
|---|---|---|
| Preparation complete | **YES** | XM8-D1..D8 complete; verdict **READY FOR RE-FREEZE** (XM8-D8): XM8-P1..P7 all PASS. Proposed diff (XM8-D5) = **18 digest re-pins + 1 membership addition** (`scena_validation_error.chord`, 397 → 398, authority WS3-TRANSITION §3 C3, commit `8ec9a05d`) — proposed only, NOT applied |
| Execution complete | **NO** | The consolidated re-freeze requires a separate Authority act (XM8-D7 is a DRAFT; the Executor issues nothing and modifies no manifest). Interim ledger remains the authoritative drift record, with the 2026-12-15 corrective reconciliation note closing the two-digest recording gap (`chord/parser/ast.py`, `chord/ir/builder.py` — both authorised WS3-D D5 changes, commit `12e9ceee`) |
| Preservation accepted | **NO** | Lockdown green and final digest recording occur at execution, after the Authority act |

**Manifest integrity verified this session:** manifest digest unchanged (`c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`), 397 members, no unexplained drift, all 18 interim-ledger drift paths recomputed and matching, and the five unpinned H4-modified surfaces (`chorais/cli/main.py`, `chorais/cli/runtime_cli.py`, `chorais/observability/_core.py`, `chord/test_runner/reporter.py`, `chorais/runtime/cli_lsp_schema_snapshot.json`) live-verified against their close-out digests.

## 3. Closure-relevant preservation consequences

- Per commission §9: "WS-3 closure SHALL NOT be recommended as unconditional while required XM8 preservation remains unexecuted." This assessment therefore carries **CL-11 as NOT MET** (see CL-D10).
- The consolidated re-freeze execution is an **administrative completion event under the standing XM8 freeze-discipline pause** (standing-pause #3), not a pause release — executing it does not lift the pause (P-D4 pause #3).
- RC-WS3C-1 is CLOSED (Authority determination, WS3-D Final Acceptance Disposition §4) and is not a preservation obligation.
- No historical evidence has been rewritten; all ledger corrections are additive notes.
