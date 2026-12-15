# WS3-D OB-D2 — `chord run` and `chorais run` Integration Report (Addendum §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Both commands reach one output contract

| Command | Integration point | Presentation |
|---|---|---|
| `chord run` | `chord/cli.py` run handler → `run_test_runner_pipeline(..., output_format=args.output)` → `chord/test_runner/reporter.py::report_run_result` | `text` → OUTPUTS block; `json`/`yaml` → additive `outputs` / `outputs_failures` keys on the printed payload; no declared outputs → canonical runtime JSON as before. `--output` was previously a reserved/unused flag; it is now consumed |
| `chorais run` | `chorais/cli/main.py::_envelope_declared_outputs` (`:76–137`), consumed at the envelope assembly point (`:1162–1172`) | Envelope gains additive `outputs` (resolved, authored order) and `outputs_failures` (attributable codes) fields; returns `None` when the composition declares no outputs so the existing envelope is unchanged (OB-15) |

Both derive declared names from the parsed source's first `output`/`outputs` block
(authored order preserved), resolve values **only** from the canonical runtime result's
declared-output channel, and exclude synthesized `_<name>_memory_write` keys. Neither
command resolves references independently (addendum §3, §7).

## 2. Smallest conformant integration

The addendum §7 requirement ("if either command uses a separate presentation route,
identify the smallest conformant integration") is satisfied: each command consumes the
same canonical resolved-output values through its own pre-existing presentation boundary
(the test-runner reporter for `chord run`; the NatosEnvelope assembly for `chorais run`).
No new presentation pathway was created; no frozen contract changed.

## 3. Failure and refusal presentation

`_last_error_code` derives the attributable diagnostic code from the accepted failure
shapes (top-level `last_error`, `accumulated_outputs.__last_error__`,
`canonical_errors`). Failures and refusals surface as explicit markers/codes; no
restricted value is disclosed (OB-D6).

## 4. Exit behaviour

Exit codes and the canonical payload used for exit decisions are unchanged; presentation
is additive on the printed payload only.
