# Batch M / M.3.2 — Cognition CLI Alignment (Specialised-Engine Model)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.2 — Hybrid Lineage Feasibility & Execution-Boundary Validation |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-hybrid-lineage-feasibility.md`, `m3-arbitration-capability-analysis.md`, `m3-execution-boundary-map.md`, `m3-cognition-cli-alignment.md`, `m3-cognitive-topology-report.md` |

**Purpose.** Reassess the Cognition CLI (`cognition/cli/`) under the Hybrid Lineage (HL) working model — "specialised engines execute; Cognition materialises and executes cognitive actors" — and classify it among {Development Harness, Materialisation Harness, Persona Harness, Cluster Harness, Rehearsal Environment} vs **Detached Runtime Surface** (multi-label allowed, evidence-based). Builds on, corroborates, or contradicts the M.3.1a predecessor analysis `m3-cognition-cli-reassessment.md`. Evidence only; **no verdict on the lineage question** — ADR-M3 is the tech lead's decision.

**Note (re-run).** This is a re-run of WS D after a prior attempt errored. Work performed from scratch; no prior WS D output was assumed. Every anchor cited below was read in the current tree during this session unless explicitly marked as carried from the M.3.0–M.3.1a verified-facts bank.

---

## §1 Scope & Method

- Corpus: `cognition/cli/`, `cognition/tools/`, `cognition/verification/`, `pyproject.toml`, `docs/COMPLETE_CLI_INVENTORY.md`, `docs/cli/` (absent — see §7), conversation-history trees (`conversation_history/`, `docs/conversation_history/`).
- Method: read code before citing; docstrings in `cognition/` treated as unreliable (≥14 modules claim skeleton over live bodies); no test runs (M-S7 pause); no intent inference.
- Sub-questions: D1 earliest purpose · D2 last known purpose · D3 surviving purpose · D4 observability value · D5 comparative harness landscape · D6 contradiction check vs M.3.1a.

## §2 Inventory

**CLI package** — `cognition/cli/` contains exactly 4 files: `__init__.py`, `__main__.py`, `main.py`, `resolve.py` (directory listing, this session). The module entry point `python -m cognition.cli` resolves via `cognition/cli/__main__.py` (recorded in Batch M M.0 draft, `conversation_history/HITL-3/Batch-M/m0-drafts/A-cognition-inventory.md:141-149`).

**Entry points** (`pyproject.toml`, read this session):
- `[project.scripts]` declares 9 console entries: `chord` :23, `chord-sanity` :24, `chord-test-all` :25, `chorais` :26, `chorais-web` :27, `sutarti` :28, `ensemble` :29, `cognition` :30, `cognition-ui` :31.
- `[tool.setuptools.packages.find]` includes only `chord*`, `chorais*`, `sutarti*`, `ensemble*` :34 — `cognition*` is omitted, so the `cognition`/`cognition-ui` entry points reference packages that are **not installable** (MP-5, confirmed live).
- Companion UI/tooling packages exist: `cognition/ui/` (directory verified this session), `cognition/tools/` = `benchmark.py`, `debug_personas.py`, `trace_viewer.py`; `cognition/verification/` = `runner.py`, `session_log.py` (directory listings, this session).

## §3 D1 — Earliest Purpose

Earliest dated cognition-CLI-adjacent artefact found: `conversation_history/cognition.provider.ollama_vllm.jsonl` (internally dated 2026-06-04T00:00:00Z; the git tree was squashed at 01e6b23 / 2026-05-31, so this is 4 days post-squash — within the verified "earliest cognition implementation 2026-06-04" window).

- `:1` (intake): ticket scope = `cognition/provider/ollama.py`, `cognition/provider/vllm.py`, `cognition/provider/dispatcher.py`, **`cognition/cli/main.py`** — the CLI file already existed and was in scope.
- `:2` (progress): "CLI provider choices now include ollama and vllm" — i.e. the CLI's `--provider` surface predates 2026-06-04 and was extended that day; changed files include `cognition/cli/main.py` and verification suites (`tests/verification/test_providers_golden.py`, `test_providers_dark.py`, `test_providers_fastlane.py`).
- `:3`, `:6` (test-delta / hotfix): smoke commands run as `python -m cognition.engine.runtime --provider ollama --persona core/analyst@1.0 --query 'Why is the sky blue'` — persona-through-provider execution was the exercised purpose; note this smoke path names `cognition.engine.runtime`, not `cognition.cli`.

**Classification of earliest evidence (supported):** at birth the cognition CLI was a provider-connected **persona/cognition execution harness** — run a persona reference through a chosen LLM provider with a query, with provider/dark/golden verification suites around it. No workflow, no runtime, no NATOS in scope.

## §4 D2 — Last Known Purpose (HITL-1 Batch C)

`conversation_history/HITL/HITL-1.0-session-log.md` — "HITL-1 BATCH C — Cognition CLI & Cognition UI Fixes (IMPLEMENTED)" (read this session):

- `:778-779`: pyproject console entries `cognition = "cognition.cli.main:main"`, `cognition-ui = "cognition.ui.cli:main"` — recorded as added in Batch C.
- `:783-784`: "Users can now call `cognition --help` directly (was `python -m cognition.cli`)" / same for `cognition-ui`.
- `:785`: "Full integration with output formatting (Batch A system)".
- `:789-798`: Batch C tests — parser/help/persona/cluster argument tests for the CLI, and output-format/summary/persona tests for the UI.
- `:851-856`: files modified — `cognition/cli/main.py` ("Truncation detection, warning output, documentation"), `cognition/ui/cli.py`, `cognition/ui/persona_viewer.py`, `cognition/ui/cluster_viewer.py` ("Registry resolution, error handling, output formatting"), `pyproject.toml` ("Console entry points for cognition and cognition-ui").
- `:914-924`: worked examples — `$ cognition --persona analyst@1.0 --query "assess state"`; `$ cognition-ui --persona analyst@1.0 --summary` / `--output json`.
- `:1300-1307`: batch metrics — "Console Entry Points: 2 (cognition, cognition-ui)" :1304; "Total Tests: 116" :1303.

**Supported reading:** the last recorded purpose-setting work made the cognition CLI a polished developer-facing **run/inspect surface**: persona/cluster selection, truncation diagnostics, standardised output formatting, plus a registry-backed UI. Nothing in Batch C connects it to the chorais runtime or to NATOS envelopes.

## §5 D3 — Surviving Purpose (Code)

Full read of `cognition/cli/main.py` (209 lines, this session). The M.3.1a anchors are all confirmed at identical lines:

- **Defaults** `_default_persona_references` :40-44 (`analyst@1.0`, `core/researcher@1.0`); `_default_cluster_reference` :47-48 (`arbiter@1.0`).
- **Fixture context** `_build_context` :59-74 — `execution_id="cli-execution-001"`, `request_id="cli-request-001"`, `user_intent="analysis"`, `risk_level="medium"`, `governance=GovernanceContext(profile_id="baseline", …)`, `determinism_seed="cli-seed-001"`, `routing_metadata={"route": "cli"}`. Synthetic, fixed, non-persistent.
- **Run loop** `run()` :100-171:
  1. Instantiates the **real** engine facade `CognitionEngineRuntime` (imported from `cognition.engine.runtime` at :9 — the real facade, not the `cognition/engine/__init__.py` stub).
  2. Resolves persona/cluster references through the registry-backed resolver (`cognition/cli/resolve.py`, imports :14; calls :110-115) — rewriting the cluster model's `persona_ids` to the resolved personas :116-128.
  3. Executes the cluster through the engine: `runtime.execute(cluster_model, persona_models, context)` :131.
  4. Selects the winning persona from `result.output_payload["selected_persona_id"]` :133-137.
  5. **Re-derives materialisation for the selected persona**: `_build_persona_prompt` :77-97 runs `behaviour.evaluate_pre_execution_behaviour`, `weights.compose_persona_weights`, `memory.allocate_persona_scope`, then `PersonaPromptBuilder().build(...)` :139 — i.e. the CLI renders the actual prompt text the engine would have sent.
  6. **Provider round-trip**: `_build_client` :51-56 (`resolve_provider_name` + `get_llm_client`); `client.generate(persona_prompt)` :141 — this is one of exactly two cognition provider call sites repo-wide (the other: `cognition/simulation/persona_scoring.py:43`, verified-facts bank).
  7. **Truncation diagnostics**: `detect_truncation` :147-150; stderr warning block :153-161.
  8. **Output**: plain `key=value` prints — `selected_persona`, `llm_output`, `truncation_detected`, `truncation_reason`, `suggested_action`, `trace_hash` :163-170. No envelope, no JSON structure, no NATOS.
- **Parser** `build_parser()` :174-199 — description "Run cognition engine with a selected LLM provider" :175; `add_global_versioning_flags(parser)` :178; `--provider` choices `openai/azure/local/gemini/claude/ollama/vllm` :180-184; `--persona` (append) :185-190; `--cluster` :191-195; `--query` default `"Assess deterministic cognition pipeline state"` :196; `--config-provider` :198.
- **Versioning-flag alignment (new detail)**: :16-25 imports the chorais CLI standard helpers from `chorais.cli.argparse_utils` (`add_global_versioning_flags`, `parse_args_with_standard_behavior`, `get_output_format_from_args_or_env`, `should_use_color`, `create_version_context_from_args`, `colorize_json_output`) with a local fallback :26-37 whose fallback `--envelope-version` help text reads "NatosEnvelope version (1=backward compat, 2=namespace-aware)" :29-30. Of these, **only `add_global_versioning_flags` is ever called** (:178); the other five are imported and never used (full-file read). `args.envelope_version` is never read anywhere in the file, and no NatosEnvelope is ever constructed — the flag is declared but inert.

**Supported reading:** the surviving purpose is unchanged from birth and Batch C — a provider-connected persona/cluster execution harness with observability prints. What the CLI uniquely still does (see §6) is expose the *materialised* artefacts; what it never does is participate in workflow execution or emit structured envelopes.

## §6 D4 — Observability Value

**Trace viewer** — `cognition/tools/trace_viewer.py` :99-130 (read this session): a standalone inspector for cognition trace files; filters by `--stage`/`--subsystem`/`--event-type` :102-104, emits compact/pretty JSON :115-121 or text lines `execution_id`, `canonical_hash`, `event_count`, `[{index}] {stage}::{subsystem}::{event_type}` :123-129. This is the reading side of the engine's deterministic trace stream (`cognition/trace/engine.py` per-event hashing, verified-facts bank).

**Dual-runtime trace-hash verification** — `cognition/verification/runner.py` :76-86 (read this session): `_collect_trace_hashes()` builds **two independent `CognitionEngineRuntime` instances**, executes both with identical models and context, and returns the pair of `trace_hash` values for comparison — a literal double-run determinism check over the engine. `run_full_verification()` :89-95 additionally drives golden/dark/fastlane pytest suites under `tests/verification/`.

**Harness tools** — `cognition/tools/benchmark.py` :9-10, :17-35 and `cognition/tools/debug_personas.py` :8-11, :18-40 (read this session): both adapt raw JSON persona/cluster definitions into engine contracts and run the real facade; `debug_personas.py` additionally renders cluster + persona prompts via `ClusterPromptBuilder`/`PersonaPromptBuilder` (:10-11). These are development-only affordances; nothing in `chorais/chorais/` imports them (zero runtime attachment, verified-facts bank).

Together with the M.3.1a six CLI-only artefacts (`m3-cognition-cli-reassessment.md:87-94` — materialised model contents, rendered prompt text, LLM round-trip output, truncation diagnostics, trace hash, arbitration metadata), the observability case is: **the CLI + tools + verification runner are the only place where authored materialisation is rendered, dispatched, and determinism-checked end-to-end.** The engine's own orchestrator loop fabricates results instead (Stage 5, `cognition/engine/orchestrator.py:200-204`, confidence 0.5 :230, no LLM — verified-facts bank), so none of these artefacts is observable through the engine loop itself.

## §7 D5 — Comparative Harness Landscape

Read this session: `pyproject.toml` (full), `docs/COMPLETE_CLI_INVENTORY.md` (:1-40, :270-300). `docs/cli/` does **not exist** in the current tree (find_path returned no matches) despite being inventoried on 2026-09-18 — see below.

- **Every subsystem got a console entry point** — `chord`, `chord-sanity`, `chord-test-all`, `chorais`, `chorais-web`, `sutarti`, `ensemble`, `cognition`, `cognition-ui` (`pyproject.toml:22-31`). A per-engine/per-subsystem CLI is therefore the **repo-wide convention**, not a cognition anomaly. Under the HL model ("specialised engines execute"), a specialised engine having its own harness CLI is the *normal shape* here — chord (language), sutarti (distributed runtime), ensemble, web each carry one.
- **The packaging split is cognition-specific**: `packages.find` includes `chord*`, `chorais*`, `sutarti*`, `ensemble*` but omits `cognition*` (`pyproject.toml:34`) → `cognition`/`cognition-ui` entries dangle (MP-5). Every *other* entry point resolves to an installed package.
- **The documentation inventory treated cognition the same way**: `docs/COMPLETE_CLI_INVENTORY.md` (dated 2026-09-18, :3) lists `docs/cli/cognition/` and `docs/cli/cognition-ui/` as "(0 files) ⚠️ Not installed" :285-286 — zero reference documentation generated for either, while chord/chorais/sutarti/ensemble got reference trees :278-284. Even at documentation level the cognition CLI was never treated as a user-facing product surface.
- **Drift finding**: that same inventory (:274-286) records a `docs/cli/` tree (README + 34 files) as existing on 2026-09-18; the directory is absent from the current tree. Removal date/reason unknown (→ §10 U-D2). The M.3.1a citation of `docs/cli/README.md:19-23` is therefore no longer verifiable in-tree.

**Supported reading:** the cognition CLI *naturally exists* in the sense that every subsystem in this repo carries a harness CLI, and the cognition one follows the same argparse/flag conventions (it literally imports the shared `chorais.cli.argparse_utils` helpers, `cognition/cli/main.py:17-25`). What is *not* natural in the same sense is that cognition's harness alone is excluded from packaging and from the documentation surface — a two-tier treatment (harness-shaped, but not productised) that is consistent with a development/validation surface and inconsistent with a production runtime surface.

## §8 D6 — New Evidence vs the M.3.1a Conclusion

M.3.1a conclusion under test: the CLI is a "development/validation surface" (`m3-cognition-cli-reassessment.md` §6/§7; explicit non-verdict :142-146). New evidence gathered this session:

1. **Versioning-flag alignment, inert** — `cognition/cli/main.py:16-25` imports the shared chorais CLI helpers; `--envelope-version` is declared via `add_global_versioning_flags` :178 (fallback copy :28-37, help text "NatosEnvelope version" :30). The flag's value is never read; no NatosEnvelope is ever constructed; output remains plain `key=value` prints :163-170. The M.0 Batch-M grounding register states the same independently: "engine CLI emits no NATOS envelope (plain prints)" (`conversation_history/HITL-3/Batch-M/session-log.md:265-275`). → *Cosmetic cross-CLI alignment; corroborates the harness reading, does not contradict it.*
2. **Entry points now present** — the M.0 draft recorded "no console script in `pyproject.toml:22-27`" (`m0-drafts/A-cognition-inventory.md:141-149`), but the current tree has `cognition`/`cognition-ui` entries at `pyproject.toml:30-31` (with `packages.find` still omitting `cognition*` :34, so still uninstallable). → *A packaging-status change post-M.0 that does not change the detached-surface conclusion (the install split persists); chronology unknown (§10 U-D1).*
3. **docs/cli/ removed** — inventoried 2026-09-18 (`docs/COMPLETE_CLI_INVENTORY.md:274-286`) but absent now, which retires one predecessor anchor (`docs/cli/README.md:19-23`) without contradicting its content. → *Evidence drift, not conclusion drift (§10 U-D2).*
4. **D3/D4/D5 code reads** all reproduce the predecessor's anchors at identical lines (`main.py:40-48`, `:59-74`, `:100-171`, `:174-199`; provider call `:141`; six CLI-only artefacts) with one addition (the versioning-flag import block). No contradicting evidence was found.

**Supported:** the M.3.1a "development/validation surface" conclusion is corroborated by all new evidence gathered this session.

## §9 Classification (Multi-Label, Evidence-Based)

| Label | Status | Evidence basis |
|---|---|---|
| **Development Harness** | **Supported** | Fixture context with fixed IDs/seeds (`cognition/cli/main.py:59-74`); harness tools `benchmark.py`/`debug_personas.py` (§6); verification runner driving pytest suites (`verification/runner.py:89-95`); not installable (`pyproject.toml:30-31` vs `:34`); zero runtime attachment (verified-facts bank: `chorais/chorais/runtime/persona_executor.py:729` reads only the IR cognition field; `execution/scena_executor.py:736-745` synthesizes cognition). |
| **Materialisation Harness** | **Supported** | The CLI is the only surface where materialisation output is rendered to prompt text (`main.py:77-97`, `:139`) and round-tripped through a provider (`:140-141`); it exposes materialised model contents incl. persona binding (`:116-128`) that production hydration drops (MP-6, verified-facts bank `chorais/chorais/cli/runtime_cli.py:318-320`; `sdk/hydration.py:929-941`). |
| **Persona Harness** | **Supported** | Persona-centric flow: `--persona` append refs (`:185-190`), persona defaults (`:40-44`), persona selection from arbitration (`:133-137`), persona prompt build (`:139`); `debug_personas.py` exists specifically for persona debugging; Batch C persona examples (`HITL-1.0-session-log.md:918`, `:922-923`). |
| **Cluster Harness** | **Partially supported** | A cluster reference is accepted and resolved (`:108`, `:115`, `:191-195`; default `arbiter@1.0` `:47-48`) and execution is cluster-driven (`:131`), but no cluster-level orchestration controls exist (no strategy/attempt flags; arbitration metadata appears only as the selected persona `:163-166`). Weak evidence relative to the persona label. |
| **Rehearsal Environment** | **Supported as a reading** | The verification runner performs literal double-run determinism checks (`verification/runner.py:76-86`); the trace viewer replays recorded traces (`trace_viewer.py:99-130`); the CLI exercises the full engine without touching production state. Carried from predecessor §5 (FOR 5 / AGAINST 5, `m3-cognition-cli-reassessment.md:98-125`); no new against-evidence found. |
| **Detached Runtime Surface** | **Supported** | Zero production-runtime attachment (verified-facts bank, anchors above); emits no structured envelope of any kind (§5; Batch-M register `session-log.md:265-275`); excluded from packaging (`pyproject.toml:34`) and from the CLI documentation product (`docs/COMPLETE_CLI_INVENTORY.md:285-286`). |

**Summary (evidence, not verdict):** the CLI supports all of {Development Harness, Materialisation Harness, Persona Harness, Rehearsal Environment}, weakly supports Cluster Harness, and supports Detached Runtime Surface. Under the HL interpretive rule (Chorais owns workflow execution; Cognition owns cognitive execution), the CLI is consistent with a **cognitive-execution harness**: it exercises cognitive execution only, never workflow execution, and is architecturally detached from the Chorais runtime. Whether that makes it a legitimate specialised-engine fixture or an orphan under ADR-M3 is the tech lead's decision.

## §10 UNKNOWN Register

| # | Unknown |
|---|---------|
| U-D1 | Chronology of the `cognition`/`cognition-ui` pyproject entry points: HITL-1 Batch C records adding them (`HITL-1.0-session-log.md:778-779`, `:855`), yet the Batch-M M.0 draft (2026-09-25) records none (`m0-drafts/A-cognition-inventory.md:141-149`); current tree has them (`pyproject.toml:30-31`). Squash limits git archaeology. |
| U-D2 | When and why `docs/cli/` (inventoried 2026-09-18 with 34 files, `docs/COMPLETE_CLI_INVENTORY.md:274-286`) was removed from the tree; predecessor anchor `docs/cli/README.md:19-23` no longer verifiable. |
| U-D3 | Contents of `cognition/ui/cli.py` were not read this session; `cognition-ui` entry-point parity (beyond the directory existing) is unverified. |
| U-D4 | Whether the `--envelope-version` flag on the cognition CLI was ever meant to be wired to output (no document found; per WS E no-intent rule this stays unknown). |
| U-D5 | Scope of CLI usage outside the grepped repo surfaces (carries predecessor U-E6, `m3-cognition-cli-reassessment.md:138`). |
| U-D6 | Whether `python -m cognition.engine.runtime` (`cognition.provider.ollama_vllm.jsonl:3`, `:6`) reflects a second, historically separate engine entry point that predates the `cognition/cli` shim; no `__main__` in `cognition/engine/` was verified this session. |
| U-D7 | Any document framing the cognition CLI as production (carries predecessor U-E3 — none found). |

---

**M-S7 PAUSE** in force. No mutations performed or authorised. No recommendation on the lineage question is made in this document; classification labels above are evidence summaries for ADR-M3.