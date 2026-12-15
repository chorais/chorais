# H4-D2 — CLI Option Implementation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D2)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: implementation record; advisory, not self-certification

## 1. Scope

Reports the implemented Q1–Q7 CLI alignment changes against the ratified
disposition and ADDENDUM WS3-D-H4, within the permitted-surface schedule
fixed at gate H4-0 (`WS3-D-H4-OPENING-SCOPE-RECORD-01.md` §6/§8).

## 2. Implemented changes by ratified decision

| Decision | Implementation | Surface(s) | Evidence |
|---|---|---|---|
| Q1 (canonical `--output text\|json\|yaml`) | Per-command `--output` with `choices=["text","json","yaml"]` added to the `chorais run` subparser (dest `run_output`, avoids argparse dest collision with observability subparsers); `chord run` already accepted the canonical vocabulary and is unchanged behaviourally | `chorais/cli/main.py` run subparser; `chord/cli.py` (unchanged behaviour) | CP-01/CP-10; live fd01/fd03 runs |
| Q2 (`chorais run --output` authorised; global alias retained) | Per-command `--output` added; global `--output-format` retained and documented; ratified precedence implemented via `_resolve_run_output_format` applied to BOTH the new-run path and the replay/hydration path | `chorais/cli/main.py` | CP-09 (both directions); CLI-PARITY families (global-only) |
| Q3 (T2 text presentation) | `_print_run_text` renders the expanded `OUTPUTS` block (authored order, typed literal rendering via `_render_text_value`) plus a concise `EXECUTION` summary (status, execution id, trace id, source, mode on replay, failure line on error). Header is uppercase by ratification and user confirmation. No-outputs compositions render the summary only — no empty OUTPUTS section | `chorais/cli/main.py` | CP-01/CP-04/CP-05/CP-08; SP-H4-01..03 |
| Q4 (fail-explicit formatting) | `chorais/cli/runtime_cli.py::format_output`: yaml `ImportError` → `RuntimeError`; unknown format → `ValueError`. `chorais/observability/_core.py::render_result`: unknown format → `ValueError`. `chord/test_runner/reporter.py::report_run_result`: yaml `ImportError` → `RuntimeError` (was silent pass-to-JSON fallthrough; dead-code hardening). `chorais/cli/main.py`: new-run yaml `ImportError` → stderr JSON + exit 1; replay-path format failure → stderr JSON + exit 1 | see ledger close-out record Row 1 | CP-10; negative-path formatter tests (H4-D5) |
| Q5 (help-text truth) | `chord/cli.py`: top-level epilog `CHORAIS_OUTPUT_FORMAT` claim now states the variable is not consumed by chord commands and presentation is selected per command with `--output`; `explain --output` help → "Reserved. Not consumed by this command"; `inspect --output` help scoped to scena/assembly inspection with inheritance flags; `test --output` help gains the ratified canonical pointer. `chorais/cli/main.py`: run `--output` help documents formats and precedence; global `--output-format` help documents the per-command precedence | `chord/cli.py`, `chorais/cli/main.py` | H4-D6; CLI-A16 (help accuracy asserted in help-text record) |
| Q6 (Sutarti CLI deferral) | No sutarti modification. Future concern recorded additively (see H4-D12 §residuals and the residual-concerns register entry) | none | H4-D6 §4; concerns register |
| Q7 (exit codes with qualifications) | No exit-code change on the new-run path (0 on terminated, existing non-success behaviour on error preserved). Replay-path format failures now exit 1 explicitly (fail-explicit). Replay exit semantics assessed and dispositioned in H4-D7 — no change required | `chorais/cli/main.py` (replay format-failure path only) | CP-12; H4-D7 |

## 3. Precedence implementation (Q2, ratified chain)

1. Per-command `--output` (post-subcommand position, dest `run_output`).
2. Global `--output-format` (pre-subcommand position).
3. Existing default (json).

Implemented in `_resolve_run_output_format`; applied identically to the new-run
and replay/hydration pathways. Verified in both directions (CP-09) plus
global-only and default-only invocations (retained CLI-PARITY families).

## 4. Frozen-contract preservation

- No `RuntimeResult` field, shape or serialisation change (grep-verified diff
  scope: presentation/help/precedence/fail-explicit only).
- No second output resolver: the T2 presentation consumes the SAME
  `_envelope_declared_outputs` values already carried on the envelope
  (`resolved`/`failures`), extended additively with `names`/`authored`
  presentation-order keys (additive keys only; existing direct-call tests
  asserting `resolved`/`failures` unaffected).
- No new subcommands; no flag removals; no exit-code semantics change.
- `chorais run` text mode is presentation-only; the canonical envelope remains
  available through json/yaml (CP families + CLI-PARITY regression).

## 5. Out-of-boundary events

None. No stop condition fired; no excluded surface was modified. One unpinned
test-fixture surface (`chorais/runtime/cli_lsp_schema_snapshot.json`) required
the Q2-authorised `run --output` flag added to its options list — ledger Row 2
of the H4 close-out gate record; not XM8-pinned; additive.

## 6. Authority boundary reminder

This report is executor evidence only. CLI acceptance and WS3-D closure remain
reserved to the Authority (Document 1 §10; H4 §15 no self-certification).
