# H3-D2 — Output-Option Compatibility Matrix (Fragmentation Findings)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

Every claim is tagged **EXECUTED (CLI-15)** (probed live in this commission) or
**STRUCTURAL (CLI-18)** (code-read-only). Line references are to the working
tree at 2026-12-15.

## 1. Six flag spellings, three meanings of `--output`

### 1.1 The six spellings (STRUCTURAL, CLI-18)

| # | Spelling | Where | Meaning |
|---|---|---|---|
| 1 | `--output-format text\|json\|yaml` | `chorais/cli/main.py` L228–235 (global, parent-level only) | Presentation format for the envelope |
| 2 | `--output text\|json\|yaml` | `chord/cli.py` L126–134 (`chord run`) | Presentation format for the run payload |
| 3 | `--output` (reserved) | `chord/cli.py` L182–188 (`chord test`) | **No-op** — accepted, documented, never consumed |
| 4 | `--output` (file path) | `chorais/cli/main.py` L651 (`chorais abyss get`); `chord/cli.py` L219 (`chord visualise`) | Destination **file path**, not a format |
| 5 | `--output` (accepted, unconsumed) | `chord/cli.py` L508–514 (`explain`); L528 (`inspect`, effective only in the scena/assembly + inheritance-flag branch) | Accepted and silently ignored |
| 6 | `--format …` | `chorais/cli/main.py` L483–489 loop + trace subcommands (`json\|table\|ndjson`, `dest="output_format"`); `governance dashboard` L867–872 (`json\|yaml\|text\|html`); `abyss list` L683–688 (`json\|yaml\|text`); `chord config list` L389–394 (`text\|json\|yaml`, dflt `text`) | Per-subcommand presentation format |

### 1.2 The three meanings of `--output` (STRUCTURAL, CLI-18)

1. **Format selector** — `chord run --output text|json|yaml`.
2. **File path** — `chord visualise --output <path>`, `chorais abyss get --output <path>`.
3. **Reserved no-op** — `chord test --output` (L182–188); silently-ignored
   variants on `chord explain --output` (never forwarded, L508–514) and
   `chord inspect --output` (only effective for the inheritance-flag branch).

## 2. `text` is not text on the chorais side (EXECUTED, CLI-15)

`chorais run --output-format text` renders **indented JSON**, not text:
`chorais/cli/main.py` L1174–1185 handles `json` explicitly, `yaml` via PyYAML,
and everything else — including `text` — falls through the `else` branch
(L1184–1185) to the identical `json.dumps(envelope, indent=2)` path.

By contrast `chord run --output text` renders the dedicated human-readable
OUTPUTS block (`chord/test_runner/reporter.py` L86–107). The same format name
produces structurally different presentations on the two canonical run CLIs.

## 3. Two derivation paths for the same declared names — parity risk (STRUCTURAL, CLI-18)

- `chord run`: declared output carriage reads the canonical result's **lowering
  metadata** (`scena_outputs`) produced at the L1→L2 boundary
  (`chord/test_runner/reporter.py` L32–84).
- `chorais run`: declared output carriage **independently re-parses the source
  file** (`chorais/cli/main.py` `_envelope_declared_outputs` L76–141, via
  `parse_chord_text` + `IRBuilder`).

Two independent derivations of the same declared names is a structural parity
risk: any future change to lowering (ordering, guards, synthesized keys) can
diverge the two CLIs without either side failing. Today both paths agree
(EXECUTED, CLI-15: identical `outputs` payloads observed on a two-output and a
three-output literal fixture), but agreement is incidental, not enforced.

## 4. Ordering divergence inside the chord presentation itself (EXECUTED, CLI-15)

On a source authored `outputs { plain: …; items: […] }`:

- `chord run --output text` renders the OUTPUTS block in **authored order**
  (`plain` before `items`).
- `chord run --output json` / `chorais` envelopes carry the `outputs` mapping in
  **key-sorted order** (`items` before `plain`) — both CLIs agree with each
  other in JSON, but neither matches the text block's authored order.

Authored-order carriage is asserted for the text path only; JSON/YAML order is
serialisation-order, not authored-order. This matters for CLI-PARITY-04
(H3-D4) and is respected in the H3 test design.

## 5. YAML support: real, fallback, pseudo, absent (STRUCTURAL unless noted)

| Surface | YAML status |
|---|---|
| `chorais run --output-format yaml` (L1174–1185) | Real PyYAML; **silent degrade-to-JSON on ImportError** — EXECUTED (CLI-15) |
| `chord run --output yaml` (`reporter.py`) | Real PyYAML; silent degrade-to-JSON on ImportError |
| `chorais governance dashboard --format yaml` (L867–872) | Real-with-fallback family |
| `chord config list --format yaml` (L389–394) | Real-with-fallback family |
| `sutarti --output yaml` (`_format_output`, `sutarti/cli/main.py` L391–401) | **Hand-rolled pseudo-YAML** (not PyYAML) — EXECUTED-skim (CLI-18) |
| `chorais trace`/observability `--format` | **YAML absent** (choices `json\|table\|ndjson`) |
| `chorais observability render_result` (`chorais/observability/_core.py` L309–314) | **YAML and text absent** (only `table`, `ndjson`, else pretty-JSON) |

## 6. Invalid-format handling: silent fall-through vs argparse rejection

| Surface | Invalid format behaviour | Evidence class |
|---|---|---|
| `chorais` global `format_output` (`chorais/cli/runtime_cli.py` L880–896) | Unrecognised format **silently renders compact JSON** (same as `json`) | STRUCTURAL (CLI-18) |
| `chord/test_runner` `render_result` family (`chorais/observability/_core.py` L309–314) | Unrecognised format silently renders pretty-JSON | STRUCTURAL (CLI-18) |
| `Reporter.report_run_result` | Unrecognised format falls through to JSON rendering | STRUCTURAL (CLI-18) |
| `sutarti _format_output` (L391–401) | Unrecognised format silently falls through | STRUCTURAL (CLI-18) |
| `chord run --output <invalid>` | **Argparse `choices` rejects: exit 2** | EXECUTED (CLI-15) |
| `chorais --output-format <invalid>` | **Argparse `choices` rejects: exit 2** | EXECUTED (CLI-15) |

The format-selection contract is therefore split: argparse enforces validity on
`chord run` and the chorais global flag, but programmatic formatters
(`format_output`, `render_result`, `report_run_result`, sutarti) substitute a
default silently.

## 7. `CHORAIS_OUTPUT_FORMAT` is documented-but-dead (STRUCTURAL, CLI-18)

`chord/cli.py` epilog (L84–95) and per-command epilog mentions (L288, L314)
claim `CHORAIS_OUTPUT_FORMAT` takes precedence over `--output-format`.
**No code reads `CHORAIS_OUTPUT_FORMAT`** (grep-verified). The only
environment variable read is `OUTPUT_FORMAT` (`chorais/cli/argparse_utils.py`
L174–198), consumed only by ensemble and version-context code. The help text
asserts precedence that does not exist — a documentation-contract defect.

## 8. Global/local `dest=output_format` collision (EXECUTED, CLI-15; flagged)

The chorais global parser defines `--output-format` with dest
`output_format` (L228–235). The trace and observability subparsers define
`--format` with **the same dest** (`output_format`, L483–489 loop). Runtime
spot-check: `chorais trace timeline --format table '{}'` rendered a **table**
— the local flag overrode the global presentation contract. Inference
(untested): a global `--output-format yaml` followed by a trace subcommand
would likewise be clobbered. Needs a dedicated runtime spot-check before any
contract change; flagged as an inference.

## 9. Silently-ignored format flags (STRUCTURAL, CLI-18)

- `chord explain --output` — accepted by argparse, **never forwarded** to the
  handler (L508–514).
- `chord inspect --output` — forwarded (L528) but consumed only by the
  scena/assembly + inheritance-flag branch; ignored elsewhere.
- `chord test --output` — documented reserved no-op (L182–188).
- `chord --output-format` (global) — accepted, never consumed; the epilog
  itself admits the handler ignores it (L92–95).

## 10. Exit-code gaps (STRUCTURAL unless noted)

| Surface | Behaviour | Concern |
|---|---|---|
| `chorais run` replay path | Returns 0 unconditionally (L1136) | Exit-code contract not coupled to outcome on replay |
| `chorais workspace-validate` | Hardcodes `status="ok"`, always 0 (L1238–1239) — EXECUTED (CLI-15) | Validation result cannot fail a caller |
| `chorais exec-scena` | Always 0 (L1261–1267) | Execution-adjacent, no outcome coupling |
| `chorais validate-chord` | Always 0 (L1268–1276) | Findings do not affect exit code |
| `chord config` family | Always 0 (L455–470) | — |
| `chorais governance summary/defaults/slo` | Always 0 | — |
| Terminated compositions | Exit 0 in **both** `chord run` and `chorais run` — EXECUTED (CLI-15) | `terminated` is the normal-completion `RuntimeResult.status` literal (`chorais/runtime/runtime_loop.py` L129–139, L631–633), so exit 0 is arguably intended; **flagged for Authority pinning** (H3-D7 Q7) |

## 11. Composition-output carriage asymmetry (EXECUTED, CLI-15 + STRUCTURAL)

- `chord run`: additive `outputs` / `outputs_failures` keys on the printed
  runtime payload; the text presentation is a dedicated OUTPUTS block reading
  lowering metadata (`scena_outputs`).
- `chorais run`: additive `outputs` / `outputs_failures` keys on the Natos
  envelope, derived by the independent re-parse (§3). There is **no text
  presentation at all** (§2).

Combined with §3 this is the central parity risk of the MVP: the same declared
names reach the user through different derivation paths and different
presentation semantics.

## 12. Observed-value matrix (EXECUTED, CLI-15 — two-output literal fixture)

| Invocation | Exit | Payload |
|---|---|---|
| `chord run --output json` | 0 | canonical payload + `outputs` (sorted order) + `outputs_failures: null`; `status: "terminated"` |
| `chord run --output text` | 0 | OUTPUTS block only, authored order |
| `chord run --output yaml` | 0 | canonical YAML incl. additive `outputs` key |
| `chorais --output-format json run` | 0 | full envelope incl. additive `outputs` key |
| `chorais --output-format text run` | 0 | **indented JSON envelope** (no text rendering) |
| `chorais --output-format yaml run` | 0 | envelope as real YAML incl. `outputs` |
| missing-reference fixture (both CLIs) | 0 | `outputs: {}`, `outputs_failures.broken.last_error_code = binding.reference.unresolved_path`, `status: "terminated"` |
| `chord run --output bogus` | 2 | argparse rejection |
| `chorais --output-format bogus run` | 2 | argparse rejection |
