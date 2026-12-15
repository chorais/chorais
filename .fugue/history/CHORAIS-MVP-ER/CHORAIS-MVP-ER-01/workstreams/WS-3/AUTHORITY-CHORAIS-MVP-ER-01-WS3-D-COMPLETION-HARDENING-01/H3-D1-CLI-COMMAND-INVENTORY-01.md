# H3-D1 — CLI Command Inventory

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

## 1. Determination

The two composition-adjacent CLIs (`chord`, `chorais`) present 27 user-reachable
subcommands between them. Exactly **two** commands are composition-output
publication surfaces in the canonical sense (`chord run`, `chorais run`); the
remainder are diagnostic, inspection, governance, registry, or execution-adjacent
surfaces. Output presentation is fragmented across **six flag spellings** and
**three meanings of `--output`**; the divergence record is H3-D2. All line
references are to the working tree at 2026-12-15.

Evidence classes: claims marked **EXECUTED (CLI-15)** were probed live in this
commission; claims marked **STRUCTURAL (CLI-18)** are code-read-only facts.

## 2. `chorais` CLI (`chorais/cli/main.py`, 1841 lines)

### 2.1 Global options (STRUCTURAL, CLI-18)

| Flag | Line | Default | Notes |
|---|---|---|---|
| `--no-color` | L204 | off | Presentation only |
| `--envelope-version` | L211 | 1 | Envelope contract version |
| `--namespace` | L220 | derived | Execution namespace |
| `--output-format text\|json\|yaml` | L228–235 | `json` | **Parent-level only**: must precede the subcommand. Degrades: `yaml` is real PyYAML with JSON fallback on ImportError; `text` falls through to the `else` branch and renders **indented JSON** (L1184–1185) — EXECUTED (CLI-15) |

`main()` falls back to `return 2` for unrecognised dispatch (L1781–1782); entry
point is `raise SystemExit(main())` (L1841), so every handler's return value
becomes the process exit code.

### 2.2 Subcommand inventory

| Command path | Defined | Purpose | Output-related flags | Trace/verbosity | Exit behaviour | Class |
|---|---|---|---|---|---|---|
| `chorais run <file>` | L239–274 | Execute a Chord composition from source file | Inherits global `--output-format` (dflt `json`); **no per-command output flag** | none (envelope only) | `1` iff canonical `status == "error"` (L1226); **replay path returns 0 unconditionally** (L1136) — EXECUTED (CLI-15): terminated compositions exit 0 | **Composition-output surface** (envelope + additive `outputs` via `_envelope_declared_outputs` L76–141) |
| `chorais workspace-list` | L275–280 | List workspaces in the workspace root | global format only | none | 0 | Diagnostic/inspection |
| `chorais workspace-validate` | L281–286 | Validate workspace layout | global format only | none | **Hardcodes `status="ok"`, always 0** (L1238–1239) — EXECUTED (CLI-15) | Diagnostic |
| `chorais workspace-overlays` | L287–292 | Show active workspace overlays | global format only | none | 0 | Diagnostic |
| `chorais exec-scena <file>` | L293–300 | Execute a canonical Scena document directly | global format only | none | **Always 0** (L1261–1267) | Execution-adjacent (no declared-output carriage) |
| `chorais validate-chord <file>` | L301–308 | Parse/lower a Chord file without executing | global format only | none | **Always 0** regardless of findings (L1268–1276) | Diagnostic |
| `chorais debug <file>` | L309+ | Debug a composition run with expanded diagnostics | global format via `format_output` | debug-oriented surface | per handler | Diagnostic |
| `chorais profile <envelope>` | ~L556 (add_observability_parser) | ProfilerV1 analyzer | `--format json\|table\|ndjson` dflt `json`, **`dest="output_format"`** (L483–489 loop) | observability filters | 1 iff result status error (`_run_observability_tool` L1031, L1061) — EXECUTED (CLI-15) | Diagnostic/inspection |
| `chorais distributed <envelope>` | L563–568 | DistributedVisualiserV1 | same `--format` pattern | filters | as above | Diagnostic |
| `chorais replay <envelope>` | L569–574 | ReplayInspectorV1 | same `--format` pattern | filters | as above | Diagnostic |
| `chorais determinism <envelope>` | L575–580 | DeterminismVisualiserV1 | same `--format` pattern | filters | as above | Diagnostic |
| `chorais lineage <envelope>` | ~L581–588 | LineageDebuggerV1 | same `--format` pattern | filters | as above | Diagnostic |
| `chorais trace {timeline\|stream\|inspect\|filter}` | L496–588 (loop); direct-form rewrite L968–981 | Trace viewer/inspection tools | `--format json\|table\|ndjson` dflt `json`, **`dest="output_format"`** — **clobbers the global flag** (EXECUTED, CLI-15: `chorais trace timeline --format table` rendered a table) | trace filters (`--domain`, `--kind`, `--error`, …) | 1 iff status error | Diagnostic |
| `chorais validate <path>` | L589–597 | Validate source files | global format | none | 0/1 (L1406+) | Diagnostic |
| `chorais abyss store <file>` | L606–635 | Store a payload into the abyss store | global format | none | per handler | Inspection |
| `chorais abyss get <ref>` | L636–659 | Retrieve a stored payload | **`--output` = FILE PATH** (L651) — third meaning of `--output` | none | per handler | Inspection |
| `chorais abyss list` | L660–689 | List abyss store contents | `--format json\|yaml\|text` (L683–688) | none | per handler | Inspection |
| `chorais registry inspect` | L696–707 | Inspect local registry state | global format | none | per handler | Inspection |
| `chorais registry distributed-inspect` | L708–727 | Inspect remote mesh registry topology (`--endpoint`) | global format | none | per handler | Inspection |
| `chorais registry check-consistency` | L728–735 | Check registry consistency | global format | none | **conditional 0/1** (L1497) | Diagnostic |
| `chorais registry query` | L736–774 | Query registry contents | global format | none | per handler | Inspection |
| `chorais governance analyze` | L782–790 | Governance analysis | global format | none | conditional | Diagnostic |
| `chorais governance summary` | L791–797 | Governance posture summary | global format | none | **always 0** | Diagnostic |
| `chorais governance defaults` | L798–804 | Show governance defaults | global format | none | **always 0** | Inspection |
| `chorais governance inspect` | L805–816 | Inspect governance state | global format | none | conditional | Inspection |
| `chorais governance compliance` | L817–832 | Compliance assessment | global format | none | conditional | Diagnostic |
| `chorais governance drift` | L833–847 | Drift detection | global format | none | conditional | Diagnostic |
| `chorais governance slo` | L848–860 | SLO status | global format | none | **always 0** | Diagnostic |
| `chorais governance dashboard` | L861–878 | Governance dashboard data | **`--format json\|yaml\|text\|html`** dflt json (L867–872) | none | per handler | Inspection |
| `chorais governance runtime` | L879–915 | Runtime governance status | global format via `format_output` (L1655) | none | conditional | Diagnostic |
| `chorais cognition …` | registered L916 via `register_cognition_subcommand` (`chorais/cli/cognition_integration.py` L932–1049) | Cognition integration surfaces | **no format flags** | none | per handler (L1658–1661) | Diagnostic/integration |
| `chorais sutarti start` | L918–932 | Start a Sutarti runtime | none | none | per handler (L1718+) | Operational |
| `chorais web` | L933–942 | Start the web UI | `--endpoint/--host/--port` family | none | per handler | Operational |
| `chorais presence` | L943–962 | Presence Admin UI server | `--endpoint/--host/--port/--mode` | none | per handler | Operational |

### 2.3 `_envelope_declared_outputs` behaviour (L76–141; STRUCTURAL, CLI-18, corroborated by EXECUTED probes)

- Read-only **independent re-parse** of the run's source file via
  `parse_chord_text` + `IRBuilder` to recover the authored `outputs` block.
- On success: envelopes the resolved terminal-stage values under authored
  declared names into an additive `outputs` key; `outputs_failures` carries
  attributable `reason` + `last_error_code` per unresolved name (via
  `_result_last_error_code` L46–73).
- When no outputs are declared the function returns `None` and the envelope is
  left byte-unchanged (OB-15 preserved) — EXECUTED (CLI-15).
- Fallback path (unparseable source): declared names taken from sorted
  non-underscore `stage_ScenaOutputs` keys; synthesized `_<name>_memory_write`
  keys are excluded.
- This is a **second derivation path** for declared output names, parallel to
  chord's lowering-metadata path (`scena_outputs`) — see H3-D2 §3.

### 2.4 `chorais run` output handling (L1107–1226; EXECUTED + STRUCTURAL)

Envelope assembly L1152–1172; print L1174–1185:

| `--output-format` | Behaviour |
|---|---|
| `json` (default) | `json.dumps(envelope, indent=2)` |
| `yaml` | Real PyYAML dump; **falls back to JSON dump if PyYAML is unavailable** (ImportError) |
| `text` | Falls through the `else` branch (L1184–1185): **identical indented JSON to `json`** — there is no text rendering. EXECUTED (CLI-15) |

The printed payload is the full envelope (`envelope_type`, `envelope_version`,
`execution_id`, `namespace`, `outputs?`, `runtime_result`, `source_file`,
`trace_id`) — declared outputs are additive keys on the envelope, not a separate
presentation block.

## 3. `chord` CLI (`chord/cli.py`)

### 3.1 Global options (STRUCTURAL, CLI-18)

| Flag | Line | Default | Notes |
|---|---|---|---|
| `--output-format` | `add_global_versioning_flags`, `chorais/cli/argparse_utils.py` L28–79 | **`None`** | **Accepted but never consumed** by chord handlers; epilog (chord/cli.py L84–95) claims `CHORAIS_OUTPUT_FORMAT` precedence that **no code reads** (grep-verified dead). `OUTPUT_FORMAT` env is read in argparse_utils L174–198 but consumed only by ensemble + version context |
| version-context flags | same helper | — | — |

### 3.2 Subcommand inventory

| Command path | Defined | Purpose | Output-related flags | Trace/verbosity | Exit behaviour | Class |
|---|---|---|---|---|---|---|
| `chord run <file>` | L106–134 | Execute a Chord composition via the test-runner pipeline | **`--output text\|json\|yaml`** (argparse choices, **no default**) L126–134 → forwarded to `run_test_runner_pipeline(output_format=…)` L543 | none | exit 1 iff canonical `status == "error"` (`chord/test_runner/cli.py` L218); `terminated` → 0 — EXECUTED (CLI-15) | **Composition-output surface** |
| `chord test <file>` | L137–190 | Run test-mode composition | `--output` **reserved no-op** (L182–188) | none | per pipeline (`run_diagnostics` L227–352; `--output` consumed only in inheritance-flags branch, dflt `text` L285) | Diagnostic/dev |
| `chord visualise <file>` | L191–228 | Emit a visualisation document | `--output` = **FILE PATH** (L219) | none | per handler | Diagnostic |
| `chord fmt <file>` | L229–241 | Reformat Chord source | none | none | per handler | Tooling |
| `chord lint <file>` | L242–254 | Lint Chord source | none | none | 0 iff lint ok (L493) | Diagnostic |
| `chord graph <file>` | L255–267 | Emit graph structure | none | none | per handler | Diagnostic |
| `chord explain <file>` | L268–291 | Explain lowering/plan | `--output` **accepted but never forwarded** (L508–514) | none | per handler | Diagnostic |
| `chord inspect {scena\|assembly\|…}` | L292–345 (targets L300) | Inspect canonical IR artefacts | `--output` forwarded L528 but **effective only for scena/assembly + inheritance-flag branch** | none | per handler | Diagnostic |
| `chord inheritance {…}` | L346–376 (targets L354) | Inheritance analysis | `--output` **consumed** | none | per handler | Diagnostic |
| `chord config list` | L377–406 (list L385) | List effective configuration | **`--format text\|json\|yaml`** dflt `text` (L389–394) | none | **always 0** (L455–470) | Inspection |
| `chord config validate` | L407–412 | Validate configuration | none | none | **always 0** | Diagnostic |
| `chord config edit` | L413–423 | Edit configuration | none | none | per handler | Tooling |
| `chord config reset` | L424–436 | Reset configuration | none | none | per handler | Tooling |

`run_test_runner_pipeline` → `run_pipeline` (`chord/test_runner/cli.py` L56–224):
exit 1 iff canonical `status == "error"` (L218) — `terminated` is the normal
completion status and exits 0 (EXECUTED, CLI-15).

### 3.3 `report_run_result` presentation (`chord/test_runner/reporter.py` L32–107)

- Signature takes the canonical result plus `output_format`.
- **No declared outputs** → payload is byte-identical to the pre-existing
  `formatter.json` canonical output (additive nothing; OB-15).
- `json` → additive `outputs` + `outputs_failures` keys on the canonical payload.
- `yaml` → real PyYAML dump with JSON fallback on ImportError.
- `text` → **dedicated OUTPUTS block only** (`_print_outputs_text_block`
  L86–107: `OUTPUTS` / `=======` header, authored-order names,
  `_render_text_value` indented rendering) — values come from the canonical
  result's lowering metadata `scena_outputs`, **not** from a re-parse.
- EXECUTED (CLI-15): text block renders authored order; JSON carriage is
  key-sorted (see H3-D2 §4).

## 4. Other entry points (`pyproject.toml` L22–32)

Classification table (one-line rationales; skim-level, no deep reads):

| Entry point | Module | What it is | Could it publish composition outputs? | Classification |
|---|---|---|---|---|
| `chord` | `chord.cli:main` | Primary chord CLI (§3) | Yes — `chord run` | **In scope** — canonical surface |
| `chorais` | `chorais.cli.main:main` | Primary chorais CLI (§2) | Yes — `chorais run` | **In scope** — canonical surface |
| `chord-sanity` | `chord.tools.chord_sanity:main` | Sanity checker for Chord files; `--output` = file path | No — writes a report file | Dev/diagnostic; **out of scope** for the `--output text\|json\|yaml` convention |
| `chord-sanity-all` | `chord.tools.chord_sanity:main_all` | Bulk sanity over a tree | No — report files | Dev/diagnostic; out of scope |
| `chord-test-all` | `chord.tools.chord_test_runner:main` | Bulk test runner; `--output` = file path | No — writes report files | Dev/diagnostic; out of scope |
| `chorais-web` | `chorais.web.standalone_cli:main` | **Deprecated** wrapper for the web UI (module marked deprecated at `chorais/web/standalone_cli.py` L18+) | No | Deprecated; out of scope |
| `sutarti` | `sutarti.cli.main:main` | Sutarti runtime CLI; global `--output text\|json\|yaml` (L142–146), `_format_output` L391–401 with **hand-rolled pseudo-YAML**; `sutarti exec` (L737–760) executes a chord **remotely** and exits 0 on transport success regardless of composition status | `sutarti exec` returns compositions' results, but via remote transport | **Execution-adjacent surface — classified out of the canonical composition-output convention for the MVP**; candidate for post-MVP alignment (H3-D7 Q6) |
| `ensemble` | `ensemble.cli.main:main` | Docs/onboarding CLI; always exit 0; fragile `in dir()` guarded format call (L123–128) | No | Docs surface; out of scope |
| `cognition` / `cognition-ui` | `cognition.cli.main:main` / `cognition.ui.cli:main` | Cognition integration + UI CLIs; no output-format flags | No | Integration surfaces; out of scope |

## 5. Count summary

- `chorais`: 34 subcommand paths (incl. sub-subcommands) — 1 canonical
  composition-output surface (`run`).
- `chord`: 13 top-level subcommands (+ inspect/inheritance/config targets) —
  1 canonical composition-output surface (`run`).
- Other entry points: 8 script names; 0 canonical composition-output surfaces
  (`sutarti exec` execution-adjacent, deferred).
