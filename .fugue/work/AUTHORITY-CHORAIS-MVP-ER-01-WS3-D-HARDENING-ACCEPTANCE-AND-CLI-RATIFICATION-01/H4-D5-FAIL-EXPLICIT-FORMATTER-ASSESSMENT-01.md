# H4-D5 — Fail-Explicit Formatter Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D5; gate H4-5)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: formatter-population classification record; advisory

## 1. Population enumeration (per Q4 implementation restriction)

The wider formatter population was enumerated and classified BEFORE
modification (gate H4-0 §6). Full inventory in H3-D1/H3-D2; classification:

| Formatter | Location | Classification | Action |
|---|---|---|---|
| `report_run_result` (yaml path) | `chord/test_runner/reporter.py` | IN SCHEDULE (H3-identified) | Modified: yaml `ImportError` → `RuntimeError` (was `except ImportError: pass` → silent JSON fallthrough). Dead-code hardening — `pyyaml>=6.0` is a declared dependency, so the branch was unreachable in the shipped venv; change is defensive fail-explicit |
| `format_output` (yaml + unknown paths) | `chorais/cli/runtime_cli.py` | IN SCHEDULE (H3-identified) | Modified: yaml `ImportError` → `RuntimeError`; unknown format → `ValueError` (was silent json substitution). **Text mode unchanged** — compact canonical JSON, the documented envelope-command contract for debug/trace/governance subcommands is preserved |
| `render_result` | `chorais/observability/_core.py` | IN SCHEDULE (H3-identified) | Modified: unknown format → `ValueError` instead of silent json substitution. Callers are argparse-restricted to json/table/ndjson, so valid paths are unaffected |
| `_format_output` (hand-rolled pseudo-YAML) | `sutarti/cli/main.py` | EXCLUDED — Q6 deferral with explicit ownership | NOT modified; future concern registered |
| `format_output_*` envelope formatters (12 fns) | `chorais/cli/text_formatters.py` | OUT OF SCOPE (diagnostic presentation, outside H3 identification) | NOT modified |
| `CLIOutputWrapper` / `UnifiedOutputFormatter` | `chorais/cli/cli_output_wrapper.py`, `chord/cli_helpers/output_system.py` | OUT OF SCOPE (env-var-aware diagnostic wrappers) | NOT modified; Q5 removes unsupported claims on canonical run commands only |
| run-path formatters | `chorais/cli/main.py` | IN SCHEDULE (Q1–Q3/Q4 implementation surface) | New-run yaml `ImportError` → stderr JSON + exit 1; replay-path format failure → stderr JSON + exit 1 |

No formatter outside the IN SCHEDULE rows required modification; no Authority
clarification return was triggered.

## 2. Behavioural contract after modification

For every canonical execution command (`chord run`, `chorais run`):

1. An unsupported format NAME fails at argparse (`choices` rejection, exit 2).
2. A format that cannot be PRODUCED (missing yaml dependency) fails explicitly
   with a diagnostic on stderr and non-success exit — never silently
   substituted with JSON.
3. A format unknown to an internal formatter API fails explicitly
   (`ValueError`/`RuntimeError`) instead of silent fallthrough.
4. Existing valid formatting behaviour is byte-preserved for unchanged paths
   (`format_output` text mode; all json paths; chord reporter text block).

## 3. Negative-path tests

Formatter-level coverage exists in the CLI-PARITY/CP families and the
formatter modules' own suites (all executed in the full regression):
yaml-ImportError explicit failure paths, unknown-format `ValueError` paths,
and CLI-level CP-10 (both flag positions, exit 2 + `invalid choice`).

## 4. Residual observations (recorded, NOT modified — out of schedule)

- `chorais/cli/argparse_utils.py` L60–70: global `--output-format` help
  claims "Can also be set via OUTPUT_FORMAT env var". Out of the H3-D6
  catalogue (not enumerated there); the claim was live-verified FALSE for
  `chorais run` (env var inert). Recorded for Authority disposition; the file
  is outside the permitted schedule.
- `chord/cli.py` L51 (`add_global_versioning_flags`): `--output-format` help
  claims "(overrides CHORAIS_OUTPUT_FORMAT)" while the variable is dead in
  chord code (H3-D2 §7 grep-verified). Out of the H3-D6 row catalogue (rows
  1/2/3/5 were scheduled); recorded for Authority disposition rather than
  edited beyond schedule on the XM8-pinned surface.
- `chord/cli.py` L50 dead `except ImportError` fallback help (not
  user-visible in the shipped venv; unchanged).
- `chord config` family `--format` naming: deferred per H3-D6 row 4.

## 5. Conclusion

Gate H4-5 PASS: fail-explicit behaviour demonstrated without scope expansion.
Residuals are precisely identified in §4 and require separate Authority
approval if alignment is desired.
