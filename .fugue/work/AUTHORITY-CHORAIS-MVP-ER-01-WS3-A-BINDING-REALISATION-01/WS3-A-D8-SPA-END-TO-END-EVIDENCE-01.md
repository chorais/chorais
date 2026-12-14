# WS3-A D8: SP-A1..SP-A4 End-to-End System Probe Evidence

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

Suite: `tests/unit/test_ws3a_system_probe_sp_a.py` — 4 passed (31 total with the C8A/GOV1 file).

## 1. Execution model

Real end-to-end execution, not component tests:

- A self-contained wheel is built at test time (phase-4 child-runner pattern —
  established WS-1 pattern; in-process probe runs are insufficient because entry
  points require installed distribution metadata).
- A child subprocess runs the composed Chord source with the System Probe plugin;
  an observer subprocess records actual `argv` of each probe invocation.
- Probe operations used (unchanged plugin): `system_name` → `uname -s`;
  `greet(value)` → `printf 'Hello %s' <value>`.

## 2. Results

### SP-A1: Input to tool — PASS
Fixture: `tool greet(value: "${inputs.query}", ...)` with hosted `query="Calum"`.
Subprocess argv: `["printf", "Hello %s", "Calum"]` — the **actual resolved value**
reached the independent process, not an unresolved marker token.

### SP-A2: Tool output to tool input — PASS
Composition chains `stage Name : tool system_name(...)` then
`stage Probe : tool greet(value: "${stages.stage_Name.system_name.output_text}", ...)`.
Subprocess receives the actual first result (the `uname -s` output). Note: plan-stage
ids are `stage_<Name>`; the author-facing `stages.` root maps to `accumulated_outputs`
keys of that form.

### SP-A3: Unknown reference — PASS
Composition references a missing value. The dependent probe subprocess **does not
start** (`observed_subprocess_starts == []`) and the failure identifies the missing
reference before execution.

### SP-A4: Literal preservation — PASS
A deliberately literal interpolation-shaped string is supplied; the subprocess receives
the literal unchanged under the explicit authoring contract (quoted literal, not a
marker expression).

**Gate WS3-A2: satisfied.** All four SP-A scenarios demonstrate actual runtime
consumption through an independent subprocess boundary, not merely successful parsing
or binding-metadata carriage.
