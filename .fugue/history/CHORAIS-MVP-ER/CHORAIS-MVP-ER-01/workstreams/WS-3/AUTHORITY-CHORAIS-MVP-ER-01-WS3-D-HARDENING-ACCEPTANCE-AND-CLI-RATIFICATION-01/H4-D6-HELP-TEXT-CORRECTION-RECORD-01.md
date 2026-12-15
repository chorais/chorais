# H4-D6 — Help-Text Correction Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D6; gate H4-6; ratification Q5)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: help-text accuracy record; advisory

## 1. Corrections applied (H3-D6 scheduled rows)

| H3-D6 row | Location | Correction |
|---|---|---|
| 1 | `chord/cli.py` top-level epilog (L84–95 region) | `CHORAIS_OUTPUT_FORMAT` sentence now states the variable is **not consumed by chord commands** and presentation is selected per command with `--output` (ratified canonical pointer). Precedence claim removed (variable is dead code — H3-D2 §7) |
| 2 | `chord/cli.py` `explain --output` help | Now: "Reserved. Not consumed by this command; explain presentation is fixed." |
| 3 | `chord/cli.py` `inspect --output` help | Scoped: "consumed by scena/assembly inspection with inheritance flags, ignored otherwise." |
| 5 | `chord/cli.py` `test --output` help | Gains the ratified canonical pointer (`chord run --output text\|json\|yaml`). |
| 6 | `chorais/cli/main.py` run help | T2 implemented, so `text` is now genuinely human-readable; help documents the formats and that `text` renders the OUTPUTS block + envelope summary (T2). Row 6 protected-surface amendment became unnecessary — Q3 T2 made the existing claim accurate by implementation |

## 2. Additive help text (Q1/Q2)

- `chorais run --output` help: lists `text|json|yaml`, states per-command
  precedence over the global `--output-format`.
- `chorais` global `--output-format` help: documents the ratified precedence
  chain (per-command `--output` → global `--output-format` → json default).

## 3. Verification

- Help text rendered and inspected for both commands (live; recorded in the
  implementation report H4-D2 §2).
- No unrelated help text modified (diff scope verified).
- CLI-A16 assessed PASS on the scheduled rows; residual out-of-catalogue
  claims below are excluded from that assessment.

## 4. Residuals (recorded, NOT edited — require separate Authority approval)

| # | Location | Residual claim | Why not edited |
|---|---|---|---|
| R1 | `chorais/cli/argparse_utils.py` L60–70 | Global `--output-format` help claims "Can also be set via OUTPUT_FORMAT env var" — live-verified false for `chorais run` (env inert) | Out of the H3-D6 catalogue; file outside the H4 permitted-surface schedule. Identified during H3-D6 but not enumerated; recorded here |
| R2 | `chord/cli.py` L51 (`add_global_versioning_flags`) | `--output-format` help claims "(overrides CHORAIS_OUTPUT_FORMAT)" while the variable is not consumed in chord | Out of the H3-D6 row catalogue (rows 1/2/3/5 scheduled); the surface is XM8-pinned and edits beyond the recorded schedule require Authority return |
| R3 | `chord/cli.py` L50 | Dead `except ImportError` fallback help text (unreachable in shipped venv; not user-visible) | Left unchanged; no user-facing defect |
| R4 | `chord config` family | `--format` naming vs canonical `--output` | Deferred per H3-D6 row 4 (backwards compatibility; separate naming pass) |

## 5. Q6 — Sutarti CLI deferral with explicit ownership

Per ratification Q6, `sutarti exec` remains outside the present CLI alignment
implementation. A future concern covering remote composition-status
propagation, genuine YAML output, explicit format failures, output-option
consistency and exit-code correctness is registered additively in the
programme residual-concerns register (no duplicate of an existing concern;
destination reconciled with the Fugue future-concern conventions). See
H4-D12 §4.
