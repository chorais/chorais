# H2-D3 — Repeatable Conformance Suite

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §2 (H2-A), §7 (H2-D3)
Executor: Zed
Date: 2026-12-15
Status: RECORDED

## 1. Suite definition

The composed conformance suite is a single pytest invocation of the accepted
WS3-D acceptance families plus the integrated journey:

```
.venv/bin/python -m pytest \
  tests/unit/test_ws3d_fixture_corpus_fd.py \
  tests/unit/test_ws3d_integrated_journey_h2.py \
  tests/unit/test_ws3d_memory_absence_realisation.py \
  tests/unit/test_ws3d_scena_output_realisation.py \
  tests/unit/test_cli_output_parity_h3.py \
  tests/unit/test_sqlite_scope_backend_d3.py -q
```

Properties:

- Preserves individual test identities and failure attribution (H2 §2).
- Every module is independently re-runnable; no hidden test-order dependence
  (each journey execution is a fresh CLI subprocess; family suites use
  isolated temporary stores).
- The probe wheel is rebuilt per session into an isolated target directory
  (same harness pattern as the accepted D5 suite); no fixed machine-specific
  paths; temporary state is removed in teardown (IE-14, IE-15).

## 2. Recorded run

Date 2026-12-15, repository HEAD at session start `12e9ceee` + untracked
WS3-D/hardening deliverables:

```
127 passed, 28 subtests passed in 26.36s
```

Breakdown by family (all green):

| Family | Suite |
|---|---|
| Fixture corpus FD-AC-01..08 (17 fixtures incl. fd15–fd17) | test_ws3d_fixture_corpus_fd.py |
| Integrated journey IE-01..16 (18 tests) | test_ws3d_integrated_journey_h2.py |
| Memory/absence MEM-*/ABS-* | test_ws3d_memory_absence_realisation.py |
| Scena-output OUT-B* (D5/D6 incl. CLI presentation) | test_ws3d_scena_output_realisation.py |
| CLI parity CLI-PARITY-01..08 (H3) | test_cli_output_parity_h3.py |
| SQLite persistence D3 | test_sqlite_scope_backend_d3.py |

## 3. Failure integrity

Any failed mandatory step fails the suite (IE-16): the journey module asserts
each phase's parsed payloads, not exit codes alone, so a silently empty
output, a converted refusal, or an unexpected mutation fails an explicit
assertion. Demonstration: `test_ws3d4_default_never_converts_refusal` and
`test_mem13_retrieval_without_write` are the executable negative-path guards.
