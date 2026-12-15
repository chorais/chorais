# H3-D3 — Canonical CLI Output-Option Recommendation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

> **RECOMMENDATION, NOT RATIFIED.** Per addendum §3 the Authority does not
> ratify in this commission. Nothing here authorises a source change.
> `chorais/cli/main.py` is a protected surface and `chord/cli.py` is XM8-pinned
> (digest 7398fc7c…); any implementation requires a separate narrow amendment.
> Rule IDs cited (CLI-05, CLI-15) are addendum references; their register text
> is not independently locatable in-repo and is cited as given.

## 1. Question

Should `--output text|json|yaml` be adopted as the canonical presentation
option for **execution-equivalent commands**, replacing the current six-spelling
fragmentation (H3-D2 §1)?

## 2. Options considered

| Option | Description | Assessment |
|---|---|---|
| A — Do nothing | Leave the fragmented surface | Fragmentation is documented (H3-D2) and internally consistent today, but every new execution-adjacent surface (e.g. `sutarti exec`) re-decides the question. Fails the completion-hardening objective |
| B — Global-only canonical option | One global `--output` on both CLIs | Rejected: chorais already demonstrates the parent-level-only weakness (flag must precede the subcommand; collides with subparser `dest=output_format`, H3-D2 §8) |
| C — Per-command canonical option (recommended) | `--output text\|json\|yaml` on each execution-equivalent command, per-command scope | Smallest consistent contract; matches what `chord run` already does |
| D — Full-surface normalisation | Apply the convention to every diagnostic/inspection command | Over-reach for the MVP: would touch trace/observability `--format json\|table\|ndjson` (a *different*, well-fitted contract for tabular diagnostics), governance dashboard `--format …\|html`, abyss — large blast radius on pinned/protected surfaces |

## 3. Recommended contract (Option C) — smallest consistent form

1. **Scope:** the two canonical composition-output surfaces only — `chord run`
   and `chorais run`. Per-command `--output text|json|yaml`.
   - `chord run` already conforms (L126–134) — no change.
   - `chorais run` has **no per-command flag** today; adding one is a bounded
     additive change to a protected surface and **requires a separate narrow
     amendment**. NOT implemented in this commission.
2. **Preserved alias:** where `--output-format` already exists (chorais global,
   L228–235), it is retained as a **preserved alias** for the same presentation
   contract — no removal, no precedence change beyond the existing
   global-then-local resolution, so existing invocations keep working
   (backwards-compatibility, CLI-05).
3. **Precedence:** per-command flag > global flag > default (`json` on chorais;
   chord `run` has no default and requires an explicit `--output`).
4. **Invalid format fails explicitly (CLI-15):** both argparse surfaces already
   reject invalid values with exit 2 (EXECUTED, CLI-15). This must become the
   norm: programmatic formatters (`format_output`, `render_result`,
   `report_run_result`, sutarti `_format_output`) must **reject explicitly
   rather than silently substitute** (H3-D2 §6).
5. **No silent degradation:** `yaml` must be real YAML or an explicit error —
   the ImportError degrade-to-JSON path (chorais L1174–1185, reporter) violates
   fail-explicit; under the canonical contract, unsupported formats are
   rejected explicitly.
6. **Out of scope (MVP):** trace/observability `--format json|table|ndjson`,
   `governance dashboard --format …|html`, `abyss`, `config list`,
   `sutarti exec`. These keep their existing contracts.

## 4. Text-mode semantics for `chorais run` — alternatives

| Alternative | Description | Assessment |
|---|---|---|
| T1 — Keep envelope | `text` continues to render the full indented JSON envelope (current behaviour, L1184–1185) | Zero change, but the format name lies: `text` is JSON. Divergence from `chord run` text remains |
| T2 — OUTPUTS block + envelope summary | `text` renders the chord-style OUTPUTS block (authored order) followed by a short envelope summary (status, execution_id, failures) | Matches `chord run` human-mode intent; loses full envelope detail in text mode (available via `json`) |
| T3 — OUTPUTS block only | Mirror chord exactly | Loses envelope context chorais operators currently rely on; envelope keys are part of chorais' operational surface |

**Recommendation: T2.** It makes `text` mean text on both canonical run CLIs,
preserves the declared-output presentation parity achieved by WS3-D D8, and
keeps the full envelope reachable via `json`/`yaml`. If the Authority prefers
minimal change, T1 is an acceptable interim state but must then be **documented
as deliberate** (text = indented JSON envelope), removing the ambiguity rather
than the divergence.

## 5. Backwards-compatibility assessment (CLI-05)

- Existing `chord run --output …` invocations: unchanged (Option C adds
  nothing to chord).
- Existing `chorais --output-format … run` invocations: unchanged (the global
  flag remains as preserved alias; default `json` unchanged).
- New `chorais run --output …` is purely additive.
- Risk: users of `chorais --output-format yaml run` with an ImportError
  environment observe a silent JSON degrade today; making yaml fail-explicit is
  a behaviour change on an edge case (PyYAML is a declared dependency,
  `pyproject.toml` `pyyaml>=6.0`, so the degrade path is effectively dead).
- `CHORAIS_OUTPUT_FORMAT`: the epilog claims precedence no code implements
  (H3-D2 §7). Either implement the precedence or remove the epilog claim —
  both are narrow amendments; see H3-D7 Q5.

## 6. Explicit non-goals

- No change to `chord/test_runner/reporter.py` presentation logic beyond what a
  ratified T2 decision would require on the chorais side.
- No modification of pinned or protected surfaces in this commission.
- No ratification, implementation, or help-text edit (H3-D6 is a plan only).
