# WS3-D OB-D1 — CLI Output Presentation Design (Addendum WS3-D-OUTPUT-01 §14)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Design

The OUTPUTS block is an additive presentation of the **canonical resolved output
contract** — never an independent resolution (addendum §3).

### Human-readable mode (`chord run --output text`)

Rendered by `chord/test_runner/reporter.py::_print_outputs_text_block`:

```
OUTPUTS
=======

system_name:
  Linux

greeting:
  Hello Calum
```

- `OUTPUTS` / `=======` header (illustrative format per addendum §3, not byte-prescribed).
- Declared names in **authored order**; resolved values indented via
  `_render_text_value` (structured values render intelligibly, nested indentation).
- Failures render as `[not resolved] <reason> (last_error: <code>)` — never a resolved
  value, never a disclosed refused value (OUT-BLOCK-5/6).

### Structured modes (`json` default / `yaml`)

- Additive top-level `outputs` key on the **printed** payload only; the canonical payload
  used for exit decisions is never modified.
- `outputs_failures` printed only when a declared output did not resolve.
- `--output yaml` serialises the same payload as YAML.
- Compositions without declared outputs render exactly as before — byte-identical (OB-15).

## 2. Visibility invariants

`report_run_result` takes no trace, verbosity or debug parameter: the block appears
whenever the composition declares outputs, independent of every diagnostic setting
(OUT-BLOCK-1/2/3). Declared outputs are part of the composition result, not diagnostics.

## 3. Boundaries honoured

No frozen `RuntimeResult` change; no second resolver; no printing from stage executors;
existing exit behaviour preserved; the canonical envelope remains available alongside
the presented block.
