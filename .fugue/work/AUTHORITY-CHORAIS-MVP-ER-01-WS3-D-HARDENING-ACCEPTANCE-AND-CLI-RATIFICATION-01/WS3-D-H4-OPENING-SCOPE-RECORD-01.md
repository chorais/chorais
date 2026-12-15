# WS3-D H4-D1 — Opening Scope and Baseline Record (Gate H4-0)

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01 + ADDENDUM WS3-D-H4
Commission: WS3-D CLI Alignment Implementation (Q1–Q7)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## Gate H4-0 Determination

**GATE H4-0: PASS.** All ten opening items verified live and read-only. No behavioural
modification has occurred in this session. Behavioural implementation is authorised to
proceed within the §8 permitted-surface schedule below, under the addendum §14 stop
conditions.

## 1. Ratified disposition recorded

CONFIRMED. `AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01`
(+ ADDENDUM WS3-D-H4) recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01.md`;
the missing verbatim record of the parent commission
`AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01` (+ Addenda H1/H2/H3) was completed
additively in the same directory this session (recording-provenance note included; no history
rewritten); `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01` recorded verbatim;
active-tranche record appended. Q1–Q7 determinations are binding.

## 2. Repository state

- HEAD: **`052dce63`** ("hardening(WS3-D): completion hardening package — recovery ADR
  candidate, CLI alignment, integrated journey evidence, documentation matrices").
- Working tree: clean except the two permanent exclusions (deliberately untracked):
  `chord-test-all-failures.json` and
  `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/ER-01-RC-FCP-01-AGGREGATE-STRATEGY-ALL.md`.

## 3. Current CLI implementations (canonical execution commands)

| Surface | Location | Notes |
|---|---|---|
| `chord run` subparser | `chord/cli.py` `_build_parser` | per-command `--output` with `choices=["text","json","yaml"]`; global `--output-format` accepted but not consumed (epilog so states) |
| `chord run` presentation | `chord/test_runner/reporter.py` `report_run_result` (L32+) | OUTPUTS block for text; full envelope for json/yaml |
| `chord` global flags | `chord/cli.py` `add_global_versioning_flags` (L48–50) | epilog env-var claims at L84–95; `--output` help texts at L288, L314 |
| `chorais` global flags | `chorais/cli/main.py` (parser preamble) | global `--output-format` precedes subcommand |
| `chorais run` subparser | `chorais/cli/main.py` L239–274 | **no per-command `--output`** (Q2 work) |
| `chorais run` handler | `chorais/cli/main.py` L1107–1226 | envelope emission + `_envelope_declared_outputs` (L76–141) |
| `chorais run` text mode | none | **does not exist** (T2 work) |

## 4. Verified existing behaviour — `chord run` (live, fd01 fixture)

| Invocation | Observed |
|---|---|
| `--output json` | Full canonical runtime envelope (trace events included) |
| `--output text` | Expanded `OUTPUTS` block (`status_line: composition-complete`); block header rendered uppercase |
| `--output xml` | argparse rejection, **exit 2** |
| `CHORAIS_OUTPUT_FORMAT=yaml` / `=text` (no flag) | Identical canonical runtime JSON both ways — **env var not consulted by the run presentation path**; epilog claim unsupported (Q5 evidence) |

## 5. Verified existing behaviour — `chorais run` (live, fd01 fixture)

| Invocation | Observed |
|---|---|
| (default) | Canonical JSON envelope; `outputs` field present (`{"status_line": "composition-complete"}`); exit 0 |
| `--output-format json` (global, precedes subcommand) | Equivalent JSON envelope |
| `--output-format yaml` (global) | Genuine YAML envelope (`envelope_type: runtime.success`, `outputs:` block) |
| `--output-format xml` (global) | argparse rejection, **exit 2** |
| per-command `--output` | **Not accepted** (absent from subparser — Q2 target) |

## 6. Formatter population enumeration and classification (Q4 schedule)

H3-D7 §Q4 identified the programmatic formatter population; the wider population has been
enumerated and classified per the ratification's implementation restriction:

| Formatter | Location | Classification | Disposition |
|---|---|---|---|
| `report_run_result` | `chord/test_runner/reporter.py` | **IN SCHEDULE** (H3-identified) | Fail-explicit alignment permitted |
| `format_output` | `chorais/cli/runtime_cli.py` (L880–890; YAML→JSON silent fallback) | **IN SCHEDULE** (H3-identified) | Fail-explicit alignment permitted |
| `render_result` | `chorais/observability/_core.py` (L309–314) | **IN SCHEDULE** (H3-identified) | Fail-explicit alignment permitted |
| `_format_output` | `sutarti/cli/main.py` (L391–401; hand-rolled pseudo-YAML) | **EXCLUDED** (Q6 deferral with explicit ownership) | No modification; future concern |
| `format_output_*` envelope formatters (12 fns) | `chorais/cli/text_formatters.py` | Diagnostic presentation surfaces, outside H3 identification | **OUT OF SCOPE** — no modification |
| `CLIOutputWrapper` / `UnifiedOutputFormatter` | `chorais/cli/cli_output_wrapper.py`, `chord/cli_helpers/output_system.py` | Env-var-aware wrapper surfaces for diagnostic commands (env behaviour genuinely implemented there) | **OUT OF SCOPE** — no modification; Q5 does not remove env-var behaviour, only unsupported help-text claims on canonical run commands |

Any formatter outside the IN SCHEDULE rows requiring modification for Q1–Q3 shall be returned
for Authority clarification before edit (addendum §7 scope restriction).

## 7. Surface classification (XM8 / frozen / protected)

- **XM8-pinned (manifest member, currently in the 18-row authorised drift population):**
  `chord/cli.py` — Q5 epilog/help-text edits are authorised; **must extend the interim ledger
  row** (original digest `7398fc7c5ca461732a8d2042a1d1460c4469e6bd18cc258913867c9e6cb03e62`
  recomputed live at opening; resulting digest recorded on modification). No other pinned
  surface is implicated.
- **Unpinned (not manifest members; live-verified)**: `chorais/cli/main.py`
  (`d85f8f43…`), `chord/test_runner/reporter.py` (`71f7ca9a…`),
  `chorais/cli/runtime_cli.py` (`c5bc075d…`), `chorais/observability/_core.py`
  (`c7fc5244…`), `chord/cli_helpers/output_system.py` (`5da50f66…`),
  `chorais/cli/cli_output_wrapper.py` (`6d240cde…`), `chorais/cli/text_formatters.py`
  (`0aa0beee…`), `sutarti/cli/main.py`. Unpinned surfaces modified for Q1–Q3 are recorded in
  the ledger's "changed but unpinned" section.
- **Frozen contracts untouched**: `RuntimeResult` shape, canonical output resolver
  (`output_bindings` pathway), governance, System Probe, parser/grammar/AST, XM8 manifest.
- **Excluded transports**: sutarti CLI (Q6), cognition CLI, web CLI.

## 8. Permitted-surface schedule for Q1–Q7 (file-level)

| # | File | Work | Basis |
|---|---|---|---|
| 1 | `chorais/cli/main.py` | Q2: add per-command `--output text\|json\|yaml` to `run` subparser + handler precedence (per-command → global → default); Q3: T2 text presentation (OUTPUTS block + concise envelope summary); Q5: accurate help text | Ratification §3 Q2/Q3/Q5; §4 permitted |
| 2 | `chord/cli.py` (pinned) | Q5: remove unsupported `CHORAIS_OUTPUT_FORMAT` claims from epilog (L84–95) and `--output` help texts (L288, L314); Q1/Q3 confirmatory only (already conformant) | Ratification §3 Q5; §4 permitted; ledger row extension mandatory |
| 3 | `chorais/cli/runtime_cli.py` | Q4: fail-explicit in `format_output` (reject unknown format; ImportError → explicit error, no JSON substitution) | Ratification §3 Q4; H3-identified |
| 4 | `chorais/observability/_core.py` | Q4: fail-explicit in `render_result` (unknown fmt raises) | Ratification §3 Q4; H3-identified |
| 5 | `chord/test_runner/reporter.py` | Q4: fail-explicit in `report_run_result` (unknown fmt raises; no silent JSON) | Ratification §3 Q4; H3-identified |
| 6 | `tests/unit/…` (additive) | CP-01..CP-12 parity tests (≥1 executing real `.chord` fixtures through each CLI); negative-path formatter tests; CLI-A01..A18 evidence | §4 permitted |
| 7 | `docs/…` matrices (additive) | Designator updates for chorais-run text mode + option alignment | §4 permitted |

**Not authorised** (stop if required): frozen `RuntimeResult`, new output resolver, Chord
output syntax, runtime governance, System Probe, Sutarti transport, new CLI subcommands, XM8
manifest modification/re-freeze, remote push.

## 9. CLI test baseline (live)

| Suite | Result |
|---|---|
| `tests/unit/test_cli_output_parity_h3.py` + `test_ws3d_scena_output_realisation.py` + `test_ws3d_integrated_journey_h2.py` | **72 passed** (fresh, 19.2s) |
| `scripts/chord-sanity-all` | **141/141, 0 errors** (fresh; accepted hardening baseline confirmed) |

Accepted full-unit baseline standing: **10,525 passed / 12 skipped / 0 failed** (hardening
acceptance; not re-run at opening per standing baseline discipline).

## 10. Interim XM8 ledger reconciliation (live)

Lockdown executed fresh: **18 failed / 3 passed / 385 subtests** — the eighteen discrepancies
match the accepted baseline one-to-one (exact paths): `context_builder.py`,
`runtime_classes.py`, `runtime_loop.py`, `stage_executor.py`, `scena/ast.py`,
`chord_to_scena.py`, `run_chord.py`, `chord/cli.py`, `ir/builder.py`, `ir/types.py`,
`chord/parser/ast.py`, `ChordParser.py`, `ChordVisitor.py`,
`golden_artifact_fingerprints.json`, `ir_error.chord/.json`, `validation_error.chord/.json`.
**Zero unexplained drift.** Ledger:
`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`. Manifest digest
unchanged; no modification; consolidated re-freeze remains deferred.

## 11. Standing pauses (all thirteen CONFIRMED BINDING)

Reviewed against the authoritative enumeration
(`AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01/DECISION-PACKAGE.md` §5
D5 ledger): (1) ADR-RX-01 implementation pause; (2) post-closure cluster
execution/activation/unfencing ungranted; (3) XM8 freeze discipline; (4) HITL-3 five-fixture
reference-corpus sentinel; (5) O-R10 consensus-before-arbitration; (6) certified-surface
authority requirement; (7) deterministic-path byte-identity expectation; (8) federated
six-peer-root shape and frozen API surface; (9) protected-area rules (`docs/adr/`,
`docs/design/`, `docs/architecture/`); (10) SD-1 PostgreSQL standing regression directive;
(11) TA-01 D-7 sharding/relationships pause; (12) ADR-0137 snapshot/preservation pause;
(13) IA-01 optimistic-concurrency deferral.

Applicability: none prohibits the H4 scope — docs-matrix updates are additive designator
work outside the protected design areas (pause #9 untouched); CLI alignment touches no
cluster/consensus/federated/preservation surface; XM8 discipline is honoured via the interim
ledger (pause #3). All thirteen RETAIN; no lift authorised or implied.

## 12. Next steps

Gates H4-1..H4-10 in addendum order, beginning with H4-1 (canonical output options: verify
`chord run` conformance; implement `chorais run` per-command `--output`), then H4-2
(precedence), H4-3 (T2 text), H4-4 (structured), H4-5 (fail-explicit), H4-6 (help text),
H4-7 (exit codes), H4-8 (CP-01..12), H4-9 (SP-H4-01..05), H4-10 (regression + XM8),
deliverables H4-D1..D12. CAND-0162 ADR quality review (Document 2) proceeds separately,
read-only.
