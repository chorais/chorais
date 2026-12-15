# H3-D4 — CLI-PARITY-01..08 Test Specification (chord run vs chorais run)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

Fixture family: literal-only declared outputs (no provider, no probe wheel) in
the WS3-D profile scaffolding (`profile chorais@1.0` / `ProbeWorker` /
`ProbeCluster` / `Main` / `ProbeSuite`), mirroring
`tests/unit/test_ws3d_scena_output_realisation.py`. Execution status for a
successful literal composition is `terminated` (normal completion) and the
process exit code is 0 on both CLIs (H3-D2 §10 — flagged for pinning).

Evidence classes: EXECUTED (CLI-15) families were implemented and run in
H3-D5; SPEC-ONLY families are specified but not executed, with reasons.

## CLI-PARITY-01 — Text success

- **Invocation:**
  - `chord run --output text <file>`
  - `chorais --output-format text run <file>` (global flag precedes subcommand)
- **Expected observable (per-surface):** chord stdout contains the OUTPUTS
  block (`OUTPUTS` / `=======` header, declared names, rendered values) in
  authored order; chorais stdout is the presentation the chorais contract
  defines for `text`.
- **CURRENT-KNOWN-DIVERGENCE (documented, H3-D2 §2):** the two CLIs do **not**
  present parity in text mode. `chord run --output text` renders the OUTPUTS
  block only; `chorais --output-format text run` renders the **full indented
  JSON envelope** (main.py L1184–1185 else-branch). Any test asserting
  cross-CLI text equality would fail; tests assert each surface's current
  behaviour and are labelled DOCUMENTED-DIVERGENCE.
- **Status: EXECUTED (CLI-15)** — implemented as divergence-assertions in
  `tests/unit/test_cli_output_parity_h3.py`.

## CLI-PARITY-02 — JSON success

- **Invocation:** `chord run --output json <file>`; `chorais --output-format json run <file>`
- **Expected observable:** both exit 0; both payloads carry an additive
  `outputs` mapping with the declared names and resolved literal values; both
  `outputs_failures` are empty/null; the two `outputs` payloads are **equal**.
- **Status: EXECUTED (CLI-15).**

## CLI-PARITY-03 — YAML success

- **Invocation:** `chord run --output yaml <file>`; `chorais --output-format yaml run <file>`
- **Expected observable:** both exit 0; both stdout documents parse as YAML
  and carry `outputs` with the declared values; the two `outputs` payloads are
  equal.
- **CURRENT-KNOWN-DIVERGENCE (documented, H3-D2 §5):** both are real PyYAML
  today, but each has a silent **degrade-to-JSON on ImportError** fallback
  (chorais main.py L1174–1185; reporter). In a PyYAML-less environment YAML
  invocations silently yield JSON on both CLIs. Tests parse with
  `yaml.safe_load`, which accepts both, and assert current (real-YAML)
  behaviour.
- **Status: EXECUTED (CLI-15).**

## CLI-PARITY-04 — Multiple declared outputs

- **Fixture:** three literal outputs declared in order
  (`alpha`, `bravo`, `charlie` — chosen alphabetically so authored order and
  key-sorted serialisation order coincide, respecting H3-D2 §4).
- **Invocation:** JSON mode on both CLIs.
- **Expected observable:** both exit 0; `outputs` keys appear in declared
  order; values equal across CLIs.
- **Status: EXECUTED (CLI-15).**

## CLI-PARITY-05 — Structured output preserved as JSON types

- **Fixture:** `outputs { items: ["alpha", "beta"] }` (mirrors the WS3-D
  `_STRUCTURED_SOURCE` pattern).
- **Invocation:** JSON mode on both CLIs.
- **Expected observable:** both exit 0; the `items` value is a JSON **list**
  (not a scalar/string rendering) equal to `["alpha", "beta"]` on both CLIs.
- **Status: EXECUTED (CLI-15).**

## CLI-PARITY-06 — Governance refusal

- **Invocation:** run a composition whose declared output resolves through a
  governance-prohibited binding root; expect refusal status and that the
  refused reference is never published as a value.
- **Expected observable:** both CLIs report the refusal consistently and
  publish no value for the refused name.
- **Status: SPEC-ONLY.** Reason: no governance-refusal fixture executable at
  the CLI subprocess level exists in the WS3-D test patterns without the
  probe-distribution/policy machinery (which this commission deliberately did
  not rebuild — see H3-D5); constructing one would require new fixture
  infrastructure beyond the H3 scope. Recorded honestly; not fabricated.

## CLI-PARITY-07 — Missing output reference

- **Fixture:** `outputs { broken: "${stages.stage_Absent.echo.output_text}" }`
  (mirrors `_MISSING_SOURCE`).
- **Expected observable:** both CLIs exit 0 (composition terminates; failure
  is attributable in the payload, not the exit code): `outputs` is empty,
  `outputs_failures.broken.last_error_code == "binding.reference.unresolved_path"`,
  and the payloads agree across CLIs.
- **Status: EXECUTED (CLI-15)** — probed live and implemented; the probe
  confirmed exit 0 with attributable failure payloads on both CLIs.

## CLI-PARITY-08 — No declared outputs

- **Fixture:** `stage End {}` with no outputs block (mirrors `_NO_OUTPUTS_SOURCE`).
- **Invocation:** JSON mode on both CLIs.
- **Expected observable:** both exit 0; the chord payload contains **no**
  `outputs`/`outputs_failures` keys (byte-identical presentation to the
  canonical no-outputs run, OB-15); the chorais envelope contains **no**
  `outputs` key (`_envelope_declared_outputs` returns None → envelope
  unchanged).
- **Status: EXECUTED (CLI-15).**

## CLI-PARITY-15-adjacent — Invalid format explicitly rejected

- **Invocation:** `chord run --output bogus <file>`;
  `chorais --output-format bogus run <file>`.
- **Expected observable:** both exit **2** (argparse `choices` rejection);
  nothing published.
- **Status: EXECUTED (CLI-15).** (Adjacent to the CLI-15 fail-explicit rule;
  named "15-adjacent" because the canonical fail-explicit rule extends to
  programmatic formatters not exercised here — H3-D2 §6.)
