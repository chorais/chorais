# H4-D3 — Compatibility and Precedence Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
Addendum: WS3-D-H4 (deliverable H4-D3; gates H4-2 and H4-8 CP-09)
Executor: Zed · Authority: figurativelycthulhu · Date: 2026-12-15
Classification: conformance evidence; advisory

## 1. Gate H4-2 — backwards compatibility checklist

| # | Requirement | Result | Evidence |
|---|---|---|---|
| 1 | Global `--output-format` remains functional | PASS | CLI-PARITY-02/03/04/05/08 families + `test_cp_09_global_applies_when_no_local` (yaml via global position) |
| 2 | Per-command `--output` takes precedence when supplied | PASS | `test_cp_09_precedence_local_over_global` — both directions (text-over-json, yaml-over-json, json-over-yaml) |
| 3 | Global option applies when no local option supplied | PASS | retained CLI-PARITY families + CP-09 global-only test |
| 4 | Existing default applies when neither supplied | PASS | CP-06/CP-12 default-json invocations; live smoke: plain `chorais run` emits canonical json envelope |
| 5 | Existing command invocations remain valid | PASS | full unit regression 10,541 passed / 0 failed; every pre-existing chorais/chord invocation shape in the test corpus exercised |
| 6 | No flag silently ignored | PASS | CP-10 invalid format rejected explicitly (exit 2) at BOTH positions; no accepted-but-unconsumed format value |
| 7 | Conflicting options follow ratified precedence | PASS | CP-09 three-directional precedence test |

## 2. Ratified precedence chain (implemented)

```
per-command --output  →  global --output-format  →  json default
```

Positions (argparse): global `--output-format` PRECEDES the subcommand
(`chorais --output-format yaml run f.chord`); per-command `--output` FOLLOWS
(`chorais run f.chord --output text`, dest `run_output`).

## 3. CP-09 precedence evidence (executed)

`tests/unit/test_cli_output_parity_h3.py::test_cp_09_precedence_local_over_global`
and `::test_cp_09_global_applies_when_no_local`, both executed against literal
declared-output Chord sources through real subprocess invocations:

| Direction | Global | Local | Observed presentation |
|---|---|---|---|
| text over json | `--output-format json` | `--output text` | OUTPUTS block, no `"envelope_type"` |
| yaml over json | `--output-format json` | `--output yaml` | parsed YAML `outputs == {"plain": "literal-value"}` |
| json over yaml | `--output-format yaml` | `--output json` | canonical JSON envelope, `outputs` typed |

## 4. Compatibility surface enumeration (no silently broken invocation)

Existing supported invocation shapes verified across the CP families and the
retained CLI-PARITY families:

- `chord run --output text|json|yaml <path>` — unchanged behaviour.
- `chorais --output-format text|json|yaml run <path>` — unchanged behaviour.
- `chorais run <path>` (no format flags) — json default, unchanged.
- `chorais run <path> --mode replay --envelope-in <env>` — replay contract
  unchanged (CP-12); format now resolves through the ratified chain.
- `chorais run <path> --output text|json|yaml` — NEW (Q2-authorised).
- Combined `chorais --output-format X run f --output Y` — NEW precedence (Q2).

No previously valid invocation regressed. No alias removed.

## 5. Environment-variable status

`OUTPUT_FORMAT` / `CHORAIS_OUTPUT_FORMAT` remain inert for `chorais run`
(live-verified: set env vars, default json still holds). The ratified Q5
determination removes unsupported help-text claims only; no new env-var
behaviour was added. Residual out-of-catalogue help claims are recorded in
H4-D6 §4 for Authority disposition.
