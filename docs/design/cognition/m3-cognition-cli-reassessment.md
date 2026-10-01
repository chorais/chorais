# Batch M / M.3.1a — Cognition CLI Reassessment (Workstream E)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.1a — Cognition Lineage Resolution & Architectural Ratification (evidence) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | ADJUDICATION EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-lineage-resolution.md`, `m3-arbitration-lineage.md`, `m3-experimental-substrate-classification.md`, `m3-superseding-decision-draft.md` |

**Purpose.** M.3.0-A classified portions of the Cognition CLI as detached or dead. M.3.1 introduced an alternate interpretation: the Cognition CLI as a **persona/cluster development harness**, **materialisation harness**, or **rehearsal environment**. Workstream E investigates this explicitly. Directive constraints honoured: *do not assume unwired implies dead; do not assume runtime attachment is desirable.* **No verdict is issued** — CLI disposition is a question reserved for ADR-M3.

---

## 1. Inventory

### 1.1 The `cognition/cli/` package

Exactly four files, all shims/wrappers: `__init__.py`, `__main__.py`, `main.py`, `resolve.py`.

The `cognition` entry point (`pyproject.toml:30`) runs `cognition.cli.main:main`. Documented behaviour (`docs/cli/cognition/index.md:13`): resolves persona and cluster references, executes the cognition pipeline, builds a persona prompt, and generates output through the configured provider.

### 1.2 Packaging defect (MP-5)

`pyproject.toml:30-31` declares scripts `cognition` and `cognition-ui`, but `[tool.setuptools.packages.find]` includes only `["chord*", "chorais*", "sutarti*", "ensemble*"]` (`:33-34`) — `cognition*` is omitted → `ModuleNotFoundError` when installed (`cognition/AUDIT_SUMMARY.txt:77-81`; `docs/COMPLETE_CLI_INVENTORY.md:284-288`). Recorded as **MP-5** (`m3-mutation-proposals.md:82-87`, pending).

### 1.3 Dead host modules

- `chorais/chorais/cli/cognition_commands.py` — zero callers incl. tests (`:176-186`, `:276-283`). Its `cognition explain/inspect` handlers lazy-load `CognitionSemanticPipeline` (`:95-103`) and the `cognition run` handler returns a hardcoded placeholder (`:243-250`).
- `chorais/chorais/cli/cognition_integration.py` — zero callers (`:36-37`, `:59-69`).
- Recorded as **MP-4** (`m3-mutation-proposals.md:82-87`, pending).

### 1.4 Production-side contrast

The production hydrate seam drops authored persona cognition: `chorais/chorais/cli/runtime_cli.py:318-320`; `chorais/chorais/runtime/hydration.py:900-958` (builds `RuntimePersona` only when passed, `:929-941`). Recorded as **MP-6** (`m3-mutation-proposals.md:96-101`, pending).

---

## 2. (a) Production Runtime Surface vs Development/Validation Surface

**Evidence-weighted answer: the Cognition CLI is a development / validation surface.**

| Evidence | Anchor |
|----------|--------|
| Single-shot rehearsal loop: bind → execute → build prompt → LLM → truncation-check → print; no daemon/server semantics | `cognition/cli/main.py:100-171` |
| Loads authored `.chord` personas (stdlib defaults `analyst@1.0`, `core/researcher@1.0`; cluster default `arbiter@1.0`) | `cognition/cli/main.py:40-48`; resolution path `cognition/registry/resolve.py:220-221` (`compile_chord_file`), `:277-286` (materialise) → `cognition/registry/chord_adapter.py:191-196` |
| Renders prompts | `cognition/cli/main.py:77-97`, `:139` |
| Invokes a real provider (`client.generate`; real HTTP for openai/claude/ollama; offline echo default `COGNITION_LOCAL_OFFLINE=1`) | `cognition/cli/main.py:140-141`; `cognition/provider/openai.py:13-21`, `claude.py:13-26`, `ollama.py:15-44`, `local.py:10-23` |
| Truncation detection + warning | `cognition/cli/main.py:147-161` |
| Trace hash surfaced | `cognition/cli/main.py:170` |
| Fixture-like hardcoded context (`execution_id="cli-execution-001"`, fixed governance profile, fixed seed) | `cognition/cli/main.py:59-74` |
| Docs place it under "Ecosystem & Development", "requires separate installation" | `docs/cli/README.md:19-23`; `docs/cli/cognition/index.md:13` |
| Production contrast: the runtime CLI hydrate seam drops authored persona cognition instead | `chorais/chorais/cli/runtime_cli.py:318-320`; `chorais/chorais/runtime/hydration.py:929-941` (MP-6) |

No evidence was found for a production reading of the CLI (UNKNOWN register, §7).

---

## 3. (b) Architectural Drift vs Intentional Separation

**Both are supported by the evidence, and they are not mutually exclusive.**

### 3.1 Evidence for intentional separation

| Evidence | Anchor |
|----------|--------|
| Deliberate tooling tranches on 2026-06-04: `cognition.tooling.observability`, `llm.integration(provider+cli)`, `ui.visualisation`, `simulation.evaluation`, `verification.full-stack` | `cognition.provider.ollama_vllm.jsonl:1-2` (dated work log); `.jsonl:2-6` |
| HITL-1 Batch C wired the entry points + UI tests | `conversation_history/HITL-1/HITL-1.0-session-log.md:778-799`, `:855-856`, `:916-924`, `:1304-1305` |
| Maintained user docs with output-format spec matching implementation | `docs/cli/cognition/index.md:1-103` (output format `:70-83` matches `cognition/cli/main.py:163-170`); `docs/cli/cognition-ui/index.md:1-87` ("renders terminal visualisations" `:13`) |
| A coherent tooling family, all instantiating `CognitionEngineRuntime`: simulation harness (real-LLM scoring), benchmark, debug (`--dry-run`), trace viewer, UI, verification (dual-runtime trace-hash equivalence) | `cognition/simulation/cli.py:89-130` (+`simulation/persona_scoring.py:40`); `cognition/tools/benchmark.py:124-197`; `cognition/tools/debug_personas.py:108-193`; `cognition/tools/trace_viewer.py:99-129`; `cognition/ui/cli.py:16-38` (+`ui/persona_viewer.py:107-160`, `ui/cluster_viewer.py:25-35`); `cognition/verification/runner.py:76-86` |

### 3.2 Drift-shaped anomalies layered on top

1. Packaging defect — the tool cannot actually be installed (§1.2): "a rehearsal space no one can install."
2. Dead host modules (`cognition_commands.py`, `cognition_integration.py`) — host-side surfaces that look wired but are not (§1.3).
3. No document explicitly states the deliberate separation — "Ecosystem & Development" (`docs/cli/README.md:19-23`) is the closest; packaging intent **UNKNOWN**.

---

## 4. (c) Artefacts Observable Only Through the CLI

Six artefacts that the CLI exposes and the production runtime (and in most cases the engine's own orchestrator loop) does not:

| # | Artefact | CLI anchor | Production/engine contrast |
|---|----------|-----------|---------------------------|
| 1 | Materialised model contents from authored chords — incl. persona binding (D-M3-05) and retained authored primitives (`chord_adapter.py:132`) | `cognition/cli/main.py:116-128` | Production hydrate drops authored persona cognition (`runtime_cli.py:318-320`; `hydration.py:929-941` — MP-6) |
| 2 | Rendered prompt text | `cognition/cli/main.py:77-97`, `:139` | The engine fabricates results instead (`cognition/engine/orchestrator.py:200-204`) |
| 3 | LLM round-trip output | `cognition/cli/main.py:140-141` | No LLM call anywhere in the engine loop |
| 4 | Truncation diagnostics | `cognition/cli/main.py:147-161`, `:163-168` | No equivalent in the engine/orchestrator path |
| 5 | Trace hash (`DeterministicTraceEngine` sha256 of the canonical stream) | `cognition/cli/main.py:170`; `cognition/engine/orchestrator.py:401-417` (`trace.canonical_hash` `:413`); `cognition/trace/engine.py:74-108` (per-event `:122-129`) | Replay/golden hydrates envelopes with stub backends without dispatching (`chorais/chorais/cli/runtime_cli.py:292-360`, stubs `:107-142`) |
| 6 | Cluster arbitration metadata (`strategy`, selected/attempted/successful/failed) | surfaced via `cognition/cli/main.py:163-166` | Produced by `cluster_executor.py:84-90` in the runtime; not observable through any cognition-side engine output |

---

## 5. (d) Rehearsal-Space Reading

**FOR (the CLI as a rehearsal environment within the Chorais architecture):**

1. It is the **only surface that closes the full authored loop** (`.chord` → materialisation → prompt → provider), which is precisely what a rehearsal space does.
2. It is embedded in a **deliberate tooling suite** (§3.1) — simulation, benchmark, debug, trace, UI, verification all instantiate the same engine.
3. **Rehearsal-shaped defaults**: offline echo provider by default (`COGNITION_LOCAL_OFFLINE=1`, `cognition/provider/local.py:10-23`); fixed sample context (`main.py:59-74`); one query per invocation with repeatable `--persona/--cluster/--query` (`main.py:174-199`).
4. It is the **only execution path for authored stdlib clusters** such as the Arbiter (`m3-arbitration-lineage.md` §4.4).
5. The simulation sibling extends the same loop into an evaluation harness (`cognition/simulation/cli.py:89-130`).

**AGAINST / caveats:**

1. **No document uses "harness" or "rehearsal" for it** — the reading is an inference from behaviour, not recorded intent (UNKNOWN, §7).
2. The rehearsal loop is **not full-fidelity**: selection logic is exercised on fabricated 0.5-confidence inputs because the LLM call sits outside `runtime.execute` (`main.py:139-141`); only the simulation CLI scores real outputs — and adds a **third** ranking convention (D-M3-09: `simulation/cluster_simulator.py:14-21`, `:32-33`).
3. Hardcoded context = a single scenario (`main.py:59-74`).
4. **Unreachable via declared entry points** (packaging defect, §1.2).
5. It rehearses a **binding convention that diverges from the production seam** (MP-6: hydrate drops authored persona cognition).

---

## 6. Answer to the Directive's Question Set

| Directive question | Evidence-weighted answer |
|--------------------|--------------------------|
| Production runtime surface or development/validation surface? | **Development/validation** (§2) |
| Is apparent isolation architectural drift or intentional separation? | **Both, layered**: intentional tooling separation (recorded tranches, maintained docs) with drift-shaped anomalies (packaging, dead host modules, undocumented intent) (§3) |
| What can be observed through the CLI that is difficult to observe through the runtime? | Six artefacts (§4) — notably authored-model materialisation contents, rendered prompts, real LLM round-trips, truncation diagnostics, trace hash, arbitration metadata |
| Should the CLI be viewed as a rehearsal space? | **Supported as a reading** (FOR 5 / AGAINST 5, §5) — a decision for ADR-M3, not for the executor |

---

## 7. UNKNOWN Register

| # | Unknown |
|---|---------|
| U-E1 | First-success code location on 2026-03-29 (shared with U-D1) |
| U-E2 | Whether the `pyproject.toml` packaging omission was deliberate or oversight |
| U-E3 | Any document framing the cognition CLI as production (none found) |
| U-E4 | Team framing: whether "rehearsal space" reflects original intent |
| U-E5 | Stdlib major/minor profile resolution intent (relates to `m3-arbitration-lineage.md` §4.3) |
| U-E6 | Scope of any CLI usage outside the grepped surfaces (sessions, scripts) |

---

## 8. Explicit Non-Verdict

CLI disposition (production surface / development harness / rehearsal space / retirement candidate) interacts directly with the ADR-M3 lineage decision: under a materialisation-only engine the CLI *becomes* the principal materialisation observatory; under a blueprint-lineage engine it would be an internal debug surface; under runtime lineage it risks orphanhood. See `m3-superseding-decision-draft.md` §3/§5.

**M-S7 PAUSE** in force. No mutations performed or authorised.