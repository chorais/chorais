# Chorais Codebase Guide

> Fugue governance overlay. This document records the repository as confirmed by the
> user during Fugue Initialise. Fugue artefacts are governance overlays, not
> replacements for existing repository organisation.

---

## Repository Overview

**Chorais** is a governance-first, deterministic execution engine for the **Chord
language**. It provides a frozen API surface, capability-based provider binding, MCP
integration, strict replay semantics, and a validated scena → IR → EffectiveIR →
runtime pipeline.

This is a **platform repository**, modelled as a **federated platform**. There is no
single authoritative implementation directory; six implementation roots exist as
peers:

| Root | Subsystem |
|---|---|
| `chorais/` | Core runtime |
| `chord/` | Language and compiler |
| `cognition/` | Cognitive services |
| `sutarti/` | Distributed runtime |
| `ensemble/` | Orchestration |
| `presence/` | Operator experience (SvelteKit dashboard) |

High-level characteristics:

- **Governance-first**: correctness, auditability, and reproducibility are first-class.
  Agents must prefer reading architectural and governance artefacts before beginning
  implementation work.
- **Python ≥ 3.10** monorepo (distribution `chorus-runtime`, defined in `pyproject.toml`)
  with nine CLI entry points (`chord`, `chord-sanity`, `chord-test-all`, `chorais`,
  `chorais-web`, `sutarti`, `ensemble`, `cognition`, `cognition-ui`).
- **Presence** is a separate SvelteKit/TypeScript toolchain embedded within the Python
  monorepo, with its own `package.json` and tests.
- Delivery is **tranche-based** (see Repository Conventions).

---

## Repository Topology

| Directory | Purpose | Classification |
|---|---|---|
| `chorais/` | Core runtime: execution, runtime, web, sdk, safety, ingress, governor, memory, orchestrator, observability, provider, registry, x10, etc. | Implementation |
| `chord/` | Chord language compiler: grammar, parser, ir, lowering, pipeline_v2, stdlib, test_runner, tools | Implementation |
| `cognition/` | Cognitive services: engine, memory, persona, router, consensus, replay, trace, validator, simulation, etc. | Implementation |
| `sutarti/` | Distributed runtime: cluster, mesh, scena, persona, provider, registry, ir, web | Implementation |
| `ensemble/` | Orchestration: personas, providers, scena_library, onboarding, lsp, workspace | Implementation |
| `presence/` | SvelteKit operator dashboard with own `package.json` and `tests/` | Implementation |
| `docs/` | Documentation, architecture, design, ADRs, audits, deliverables, governance docs | Architecture / Documentation / History |
| `governance/` | Governance rules: canonicalization, concurrency, evaluator, federation, runtime, diagnostics, tranche_closure | Architecture (Priority 2) |
| `spec/` | Language and behavioural specification: `chord.ebnf`, `core/`, grammar guard pins | Architecture (Priority 3) |
| `.fugue/history/` | Canonical conversation history organised by tranche/branch/batch | History (canonical) |
| `tests/` | Primary validation suite | Validation |
| `archive/` | Closed/legacy artefacts (build artifacts, consolidated, ecosystem-legacy, fugue_docs, pre_x144, snapshots, tools-v1) | Archive (always protected) |
| `standard_library/` | Standard clusters and personas | Implementation (supporting content) |
| `ecosystem/` | Agent bundles, context bundles, blueprints, provider capability catalogue, runtime contract suite, scena pattern library | Implementation (supporting content) |
| `examples/` | Example artefacts | Implementation (supporting content) |
| `editors/` | Editor integrations (`vscode`, `zed`) | Tooling |
| `scripts/` | Tooling, CI and regression runners (e.g. `run_ci_checks.sh`), generators | Tooling / Validation |
| `docker/` | Container definitions (base, ingress, presence, web) | Infrastructure |
| `dashboards/` | Observability dashboards (grafana, prometheus, traces, logs, correlation) | Infrastructure |
| `.github/` | CI workflows | Tooling |
| `graphify-out/` | Generated knowledge-graph output | Generated |
| `cli_outputs/` | Generated CLI output captures | Generated |
| `chord/parser/generated/` | Generated parser code — never hand-edit | Generated |
| `tests/results/` | Test results under `<BRANCH_NAME>/<TRANCHE_ID>` | Generated (structured) |
| `.generated-backup/` | Timestamped backups of generated artefacts | Generated / Protected |

Root files: `pyproject.toml`, `requirements.txt`, `uv.lock`, `Makefile`, `ruff.toml`,
`.coveragerc`, `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, install scripts
(`install.sh`, `install.bat`, `install.ps1`, `activate.sh`), plus a number of stray
generated test-result JSON files at root (see Agent Guidance).

---

## Implementation Locations

There is **no single authoritative implementation root**. The repository is a
federated platform with six peer implementation roots:

- **`chorais/` — core runtime.** The largest subsystem. Notable areas: `execution/`
  (orchestrator, evaluators, governor, safety, memory), `runtime/` (chaos, fastlane,
  mcp, orchestration, user_runtime), `web/` (api, auth, rbac, routes, session,
  security, telemetry), `sdk/` (fixtures, golden), `lsp/`, `distributed/`, `scena/`
  (canonicalisation, expansion, validation), `persona/`, `cluster/`, `natos/`, `x10/`.
- **`chord/` — language and compiler.** Grammar → AST → IR → EffectiveIR pipeline,
  parser (with generated components under `chord/parser/generated/`), lowering,
  pipeline_v2, stdlib, test_runner, CLI tools.
- **`cognition/` — cognitive services.** Engine, memory, persona, router, consensus,
  delegation, replay, trace, validator, verification, simulation, epistemic_ops,
  provider certification, prompt_builder, and the cognition CLI/UI.
- **`sutarti/` — distributed runtime.** Cluster, mesh, scena/scena_ir, persona,
  provider, registry, ir, engine, web, CLI.
- **`ensemble/` — orchestration.** Personas, providers, scena_library, onboarding,
  lsp, workspace, freeze manifests.
- **`presence/` — operator experience.** SvelteKit application; separate JS/TS
  toolchain with `src/` and `tests/`.

Supporting content packages: `standard_library/` (standard clusters and personas),
`ecosystem/` (published ecosystem content and contract suites), `examples/`,
`editors/`.

**Important:** the repository root is *not* the runtime root. The root contains
governance, documentation, platform configuration, and history; implementations live
in the subdirectories above.

---

## Architecture Sources

All three tiers are authoritative, each for a different concern:

**Priority 1 — Architecture (structural intent)**
- `docs/architecture/`
- `docs/design/`
- `docs/adr/` — architecture decision records; decisions are expected to survive
  sessions and be recorded here.

**Priority 2 — Governance (operating constraints)**
- `governance/` — canonicalization, concurrency, evaluator, federation, runtime,
  diagnostics, tranche_closure.

**Priority 3 — Specification (language and behavioural requirements)**
- `spec/` — `chord.ebnf`, `core/`, grammar guard pins.

**Rule:** agents should read architectural and governance artefacts *before*
beginning implementation work.

---

## Historical Sources

- **Canonical history: `.fugue/history/`** — the definitive, authoritative
  record of project evolution. Organised by tranche and megatranche (e.g.
  `BRANCH-0_core-runtime/`, `HITL-3/`, `SUTARTI_distributed-runtime/`,
  `CIET-2.9_*/`), with work batches and session outputs inside. All other former
  conversation-history locations have been removed and their contents moved here.
- **Secondary history (under `docs/`):**
  - `docs/audit/`
  - `docs/design/`
  - `docs/deliverables/`
  - `docs/governance/`
  - `docs/spec/`
  - other `docs/` folders as required
- **Legacy history: `archive/`** — documents contained within `archive/` (including
  `archive/fugue_docs/`, the former location of Fugue session logs).

---

## Validation Sources

- **Primary validation: `tests/`** — extensive suite: `unit/`, `integration/`,
  `int/`, `e2e/`, `smoke/`, `golden/`, `dark/`, `freeze/`, `replay_golden/`,
  `compatibility/`, `concurrency/`, `runtime*`, `scena/`, `chord/`, `cognition/`,
  `sdk/`, `mcp/`, `fixtures/`, `testdata/`, `results/`, and many tranche-named test
  files (`test_hitl_3_batch_*.py`, `test_*_x*.py`).
- **Secondary validation: `presence/tests/`** — the SvelteKit dashboard's own suite.
- **Execution validation:** CI scripts (`scripts/run_ci_checks.sh` and the other
  `scripts/run_*` / `scripts/check_*` runners) and Makefile targets (`test`,
  `test-fast`, `test-coverage`, `lint`, `format-check`, `canon-status`,
  `canon-check`).

### Result and fixture conventions (mandatory)

- **Test results** must be stored in `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`
  where:
  - `BRANCH_NAME` is the overarching branch/megatranche name, e.g. `CEIT`, `CIET`,
    `HITL-3`, `ECOS`, `GOV`, `RC`;
  - `TRANCHE_ID` refers to a specific connected set of work units, e.g. `Batch-K`,
    `2.9`.
  - Existing structure confirms this: `tests/results/HITL-3/Batch-K/` etc., with an
    `INDEX.md` at the results root.
- **Example chord files** must be created in `tests/fixtures/<purpose>/` where
  `<purpose>` is a small name representing the focus of the working unit, such as
  `persona`, `scena`, `execution`, `concurrency`.

---

## Protected Areas

### Always protected
- `archive/` — never modified automatically.

### Normally protected (no automatic modification)
- `.fugue/history/` — **with the open-tranche exception below.**
- `.generated-backup/`
- `graphify-out/`
- `chord/parser/generated/`
- `.venv*` (`.venv/`, `.venv_py312/`)

**Open-tranche exception:** during a specific tranche/work unit, items under
`.fugue/history/` that are recorded outputs for that tranche — such as session
logs, DECOR files, and so on — are **mutable while that tranche is open**. Once a
tranche is closed, those files become nominally protected and must not be amended
without explicit approval from the user.

### Requires explicit approval before modification
- `docs/architecture/`
- `docs/design/`
- `docs/adr/`

---

## Repository Conventions

- **Tranche-based delivery.** Historical work is organised into:
  - Tranches and Megatranches
  - Branches
  - Work Batches
  - Session logs
  - Decision logs
  - Numbered milestone identifiers (e.g. `X39`, `X443`, `HITL-3 Batch-M`) appear
    throughout tests, scripts, and history.
- **Conversation history is the primary record** of project evolution.
- **Architecture decisions** are recorded as ADRs in `docs/adr/` and are expected to
  survive sessions.
- **Design documents** live under `docs/design/`.
- **System contracts** always have the filename suffix `-contract.md`.
- **Runtime implementation and repository root are not the same location** — never
  assume they are.
- **Governance-first.** Agents should read architectural and governance artefacts
  before beginning implementation work.
- **Fugue artefacts are governance overlays**, not replacements for existing
  repository organisation.
- **Tooling:** Python ≥ 3.10; ruff (`line-length = 120`, `target-version = py310`);
  pytest with `slow`, `integration`, `unit` markers; Makefile-driven workflows; two
  virtualenvs exist (`.venv/`, `.venv_py312/`) — `activate.sh` and the install
  scripts manage environment setup.

---

## Agent Guidance

How future agents should navigate this repository:

1. **Do not assume repository root and runtime root are the same.** The root holds
   governance, documentation, history, and platform configuration. Implementation
   lives in `chorais/`, `chord/`, `cognition/`, `sutarti/`, `ensemble/`, and
   `presence/`.
2. **There is no single implementation root.** Identify which subsystem(s) a task
   touches. Cross-subsystem changes must respect each subsystem's contract tests
   (contracts are `-contract.md` files) and the frozen API surface.
3. **Read before writing.** Consult `docs/adr/`, `docs/design/`, `governance/`, and
   `spec/` before implementation work.
4. **History is read-mostly.** Read `.fugue/history/` for context. Only write
   there when your tranche is open and the file is a recorded output of that tranche
   (session logs, DECOR files, etc.).
5. **Test results have one home:** `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`.
   Never write test results to the repository root.
6. **Fixtures have one home:** `tests/fixtures/<purpose>/` with a purpose-named
   subdirectory.
7. **`archive/` is read-only** for agents, always.
8. **Do not hand-edit generated code:** `chord/parser/generated/` (regenerate via
   `scripts/rebuild_chord_parser.sh` and related generators in `scripts/`),
   `graphify-out/`, `.generated-backup/`.

### Common sources of confusion

- **Stray root-level generated outputs.** `test-*.json`, `testsuite-*.json`,
  `test-output.txt`, `audit.jsonl`, `vis.json`, `artefacts.txt`,
  `AUDIT_SUMMARY.txt`, `FINAL_VERIFICATION.txt`, `_diag_golden.py`,
  `cognition-existing.txt`, `doc-files.txt`, `documentation-files.txt` at the
  repository root are stray/legacy generated artefacts. They are not authoritative;
  do not add new files of this kind — results belong in `tests/results/`.
- **Build outputs at root.** `chorus_runtime.egg-info/`, `__pycache__/`,
  `.pytest_cache/` are build/test residue, not source.
- **Two virtualenvs.** `.venv/` and `.venv_py312/` both exist; use the install
  scripts or `activate.sh` rather than guessing.
- **Presence is not Python.** It is a SvelteKit/TypeScript application with its own
  package manager, build, and test commands inside the Python monorepo.
- **Consolidated history.** Former `docs/conversation_history/`,
  `docs/conversation-history/`, and `fugue_docs/` locations no longer exist; their
  contents were moved (conversation history → `conversation_history/`, fugue docs →
  `archive/fugue_docs/`). Do not recreate them. On 2026-10-13 the history corpus
  moved once more: `conversation_history/` → `.fugue/history/` (the retired original
  is preserved at `archive/conversation_history/`).
- **`docs/audit` (singular)** is the surviving audits location; a former
  `docs/audits/` (plural) has been consolidated into it.