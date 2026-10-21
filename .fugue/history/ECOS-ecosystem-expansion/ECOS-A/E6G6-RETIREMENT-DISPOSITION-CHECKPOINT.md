# E6/G6 Retirement Disposition Checkpoint — ECOS-A

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Checkpoint | E6/G6 Retirement Disposition (commissioned AD-32, 2026-10-16) |
| Status | BRIEFING COMPLETE — authority dispositions pending (per-item, D3 discipline) |
| Date | 2026-10-16 |
| Authority basis | AD-26…AD-33 · AD-1/D1 (S7(a) classification) · AD-3/AD-15 (no omnibus enactment) · AD-25 (retirement ≠ convergence) · ADR-0078 (ratified, C1–C5; clause 3) · AO-1…AO-5 |
| Evidence base | WU-3A/3B/3C/3D/3E · POST-CONVERGENCE-PIPELINE-MAP.md (§4/§5 post-WU-7 revision) · WU-4 spec §3 register · WU-7 record · WU-8 planning checkpoint §4–§6 · WU-8 completion §11/§13 · **live census executed this session (2026-10-16, cited file:line)** |
| Non-goals honoured | No retirement executed · no code modified · no ADR/spec changed · no rulings taken · read-only census + this briefing |

---

## 1. Executive Summary

The AD-32 minimum review set was censused live against the repository. Every candidate was located, its production/test import graph enumerated, and its XM8/export-gate exposure checked. Headline findings:

1. **The v2 runtime estate is XM8-clean.** No `*_v2.py` module, no `chord/pipeline_v2` file, and neither `scena_executor.py` nor `debug_cli.py` appears in the lockdown manifest — retirement of the v2 family creates **zero new E3 drift** (unlike every convergence WU, which grew the ledger).
2. **The v2 estate is x140/x141-clean.** The frozen API surface (`frozen_symbols`, 74 names) contains **no v2 symbol**; v2 names enter `chorais.runtime` via non-`__all__` import lines (`runtime/__init__.py:257–270`) that no freeze test asserts. Export removal is freeze-neutral.
3. **The v2 runtime estate is import-atomic.** `sealing_v2` imports spine types (`sealing_v2.py:8–10`); `runtime_loop_v2` imports the whole spine (`runtime_loop_v2.py:7–17`). Spine, sealing and hooks cannot be retired in separate acts without breaking intermediate states — they retire **as one atomic act**, together with their test estate (b12/b13, x27 v2 lanes, x27 sealing/hooks suites).
4. **The x27 distributed suite family is a mixed estate.** Of 24 files referencing sealing/hooks, several also exercise **live** machinery (`provenance_chain`, `replay_contract`, `operator_config` — e.g. `test_distributed_envelope_flow_x27.py:22–23,304`; `test_distributed_governance_chain_x27.py:11–36`; `test_failure_modes_x27.py:15–16`). Retiring the v2 vehicles therefore requires a **per-file triage** that preserves live-distributed coverage, not wholesale suite deletion. This is the checkpoint's principal execution risk and the reason sealing/hooks were always flagged cross-tier (POST map §5; SC5/E9 adjacency).
5. **`chord/pipeline_v2` has exactly two production importers, both diagnostic CLI surfaces**, plus one hard structural dependency: `persona/capability_resolution.py:8` and `persona/semantic_enforcement.py:9` import v2 types, are pulled in by `chorais/persona/__init__.py:1,19`, and therefore load on **every** `chorais.persona.registry` import — including from the executed-path-adjacent `execution/hub.py:241,1819`. The package cannot be deleted without first dispositioning the persona type binding.
6. **S7(a) transport surface and `_build_execution_graph` diverge sharply**: the former is live, frozen-API-adjacent (`ScenaExecutor` is in `frozen_symbols`), x112-covered, and AD-1-classified owned/visible/documented; the latter has **zero references anywhere** (`scena_executor.py:537` sole occurrence). They should not share a disposition.
7. The register's consolidation residue is now precisely mapped: R2/R5/R9/R10 are **landed** (enactment satisfied); R1, R3, R6, R11 remain executable per-item; R7/R8 fold into the dormant-provider-path retirement; the D1-extension `_canonical_error` instances sit in three **pinned-clean** files (new-drift events if consolidated).

No dispositions are taken here. §9 provides the per-item matrix for authority ruling.

---

## 2. Mandate, Method and Evidence Standards

**Mandate (AD-32):** determine **Retire / Retain / Retain Pending / Transfer Ownership** for the minimum review set: RuntimeLoopV2 family · pipeline_v2 family · distributed_hooks_v2 · sealing_v2 · compile_scena_ir_v2 · `_fallback_*` family · executor transport surface · `_build_execution_graph` shim · b12/b13 suites · runtime `__init__` exports · remaining consolidation residue — using the WU-3D/WU-7/WU-8 inventories.

**Method:** read-only census executed 2026-10-16 against head state: reference greps per candidate (`--include=*.py` across `chorais/`, `chord/`, `tests/`), import-direction checks on every v2 module, manifest pin checks against `tests/fixtures/mvp/lockdown_manifest.json` (408 entries; 80 `tests/` entries, **0** x27/x112), freeze-manifest review (`chorais/runtime/api_freeze_manifest.json`, `cli_lsp_schema_snapshot.json`), and targeted reads of every claimed-caller site. Prior-record claims (WU-3A/3B/3D) were re-verified against current code, not assumed.

**Standards:** per-item dispositions only (AD-3/AD-15 — no omnibus). Proposals in this briefing are **non-authoritative**; the ruling column of §9 is authority's. No retirement act is authorised or executed by this document. E-series non-absorption holds (AD-25).

---

## 3. Disposition Framework — Gates Binding Any Retire Ruling

| Gate | Effect on retirement execution |
|---|---|
| **E3 / XM8** | v2 estate unpinned → XM8-neutral. Exceptions: R1 (`scena/compiled.py` **is pinned**, manifest line 218 — deletion requires programme-close manifest drop, WU-5 `expanded.py` precedent); D1-extension consolidation would add drift on `predicate_evaluator.py`, `tool_invoker.py`, `runtime_loop_observability.py` (pinned-clean, manifest lines 167/180/185). |
| **x140/x141** | `ScenaExecutor` is a frozen symbol (retaining the class is freeze-consistent). v2 exports are outside the frozen surface. The `debug` CLI command is pinned in `cli_lsp_schema_snapshot.json` — retiring it requires an evidence-first snapshot act. `registry dependencies` removal is expected snapshot-neutral (positional *name* `registry_command` unchanged; choices not enumerated) — verify at execution. |
| **SC5 / E9** | No sutarti/mesh/distributed-substrate surface is touched by any candidate act. The x27 triage classifies **test files**, not substrate. Sealing/hooks retirement is SC5-adjacent only via the x27 test estate; per-file triage (§4 finding 4) is mandatory before any act. |
| **SC2 / SC6** | Live-coverage preservation: any x27 file whose assertions exercise live behaviour through a v2 vehicle must be rewired to the live equivalent or explicitly re-owned — not deleted silently. |
| **ADR-0078** | D1/AD-30/AD-31: v2-side C1/C2 obligations are **discharged by removal**. Each retirement act must capture disposition evidence (removed-surface inventory + final census) into the closure evidence package so clause 3's condition is auditable as moot. |
| **AO-1…AO-5 / SC3/SC4** | Retirement only *removes* dormant surfaces; no compatibility wrapper, forwarding layer, or replacement entry point may be created for anything retired (WU-3D rules continue to bind). |
| **E8 naming** | Full v2 retirement eliminates the v2-named dormant surfaces; E8 shrinks to record-only (no live v2-named surface remains in `chorais/runtime` after the atomic act). |

---

## 4. Census Findings (facts established this session)

| # | Finding | Evidence |
|---|---|---|
| F-1 | v2 spine family = 8 modules (`runtime_loop_v2`, `invocation_executor_v2`, `invocation_planner_v2`, `state_transition_v2`, `recovery_v2`, `errors_v2`, `routing_v2`, `persona_gate_v2`); closed import cluster with `sealing_v2` and `distributed_hooks_v2`; imports authorities (`canonical`, `replay_validation`) but no authority imports any v2 module | `runtime_loop_v2.py:7–17`; `sealing_v2.py:8–10`; POST map §4 |
| F-2 | Zero production callers of the spine — inbound references are `runtime/__init__.py:257–270` exports and tests only | census A1/A2; POST map §1 (re-verified) |
| F-3 | Authority-module v2 mentions are docstring provenance only (`canonical.py:4–5`, `error_registry.py:5–6`, `state_transition.py:3–11`, `chord/ir/types.py:127–128`) — no live import | census F1 |
| F-4 | No v2 module, no `chord/pipeline_v2` file, `scena_executor.py`, `debug_cli.py`, `chord_runner.py`, `cli/main.py` are XM8-pinned | manifest grep (0 hits) |
| F-5 | x140 `EXPECTED_PUBLIC_API` (74 names) and x141 `frozen_symbols` contain no v2 name; `frozen_modules` = `[chorais.runtime, chorais.runtime.entrypoint]` only | `test_runtime_api_surface_freeze_x140.py:8–85`; `api_freeze_manifest.json` |
| F-6 | `chord/pipeline_v2` production importers: `cli/chord_runner.py:16,201` (via `registry dependencies` CLI subcommand, `main.py:1365–1379`) and `cli/debug_cli.py:12,258` (the `debug` command, `main.py:211–258,1163–1192`) | census P1/G1 |
| F-7 | Persona hard coupling: `persona/capability_resolution.py:8` + `persona/semantic_enforcement.py:9` import `EffectiveScenaIRv2, ScenaIRv2`; re-exported by `chorais/persona/__init__.py:1,19`; package-init executes on every `chorais.persona.registry` import — including `execution/hub.py:241,1819`, `execution/discovery.py:48`, `runtime_cli.py:34`, `provider_registry_shim.py` | census F2/Q1/Q2 |
| F-8 | Persona capability-resolution / semantic-enforcement functions have **zero production callers**; consumer set = persona matrix/verification suites (dark/golden/fastlane) | census L1/Q2 |
| F-9 | `assembly_lowering.py` (the "retained production-soaked" module) is **test-only** today: importers = h1/h2 + defaults-registry suites; no production import | census P2 |
| F-10 | `_fallback_*` family = exactly two orphaned helpers in `debug_cli.py` (`_fallback_scena_envelope:262`, `_fallback_runtime_envelope:284`), uncalled since M.2.1 D-6 unmask; all other `_fallback` matches are live machinery (provider retry-fallback, parser, import-graph, v1 fallback-policy handling) | census H; WU-3A :58,:159; WU-3B :258,:266; WU-3C :293 |
| F-11 | b12/b13 = 33 tests importing `runtime_loop_v2`/`distributed_hooks_v2` (b12: 22, b13: 11); `test_end_to_end_pipeline_x27.py` constructs `RuntimeLoopV2()` at 3 sites (`:427–453`) | census J |
| F-12 | x27 sealing/hooks estate = 24 files (4 dark, 4 golden, 4 integration, 12 unit); mixed with **live** coverage of `provenance_chain`, `replay_contract`, `operator_config` | census A2/W1/X |
| F-13 | `_build_execution_graph` = single definition `scena_executor.py:537`, zero other references (zero test hits confirmed) | census C2 |
| F-14 | S7(a) transport symbols live in `scena_executor.py`; x112 dark/golden suites cover graph normalisation; `ScenaExecutor` is a frozen export | census C3; x140; AD-1 |
| F-15 | R-item residue: R2 (S5) and R5 (A3) landed in WU-5; R9 (T5) landed in WU-6; R10 satisfied per WU-7 T3; remaining = R1, R3, R6, R11 (+R7/R8 folding into provider-path retirement) | WU-4 spec §3; WU-7 §4 |
| F-16 | `never` predicate kind: reserved-but-unused posture documented at `executable_plan.py:136–140`; only other consumer is `predicate_evaluator.py:56–57`; no scena/lowering source emits it | census T1/T2/M1 |
| F-17 | R3 rename surface: `chorais/routing/route_execution_plan.py:68` defines a class literally named `ExecutionPlan` (colliding with `scena/compiled.py:248`); consumers = `routing/__init__.py`, `distributed_router.py` (live), 3 x27 routing suites | census K2/N |
| F-18 | R1 surface: `scena/compiled.py` importers = `scena/__init__.py:20–29` re-export + 2 test files (`test_execution_plan_x5005.py`, `test_scena_data_model_x5000.py`); file is XM8-pinned | census K1 |
| F-19 | `orchestration_surface_compatibility.py` is **live orchestration-family infrastructure** (consumed by pinned `orchestration/*` modules), not a v2 remnant — outside this checkpoint's retirement set; recorded for WU-9 (S4 naming scope) | census B3 |

---

## 5. Candidate Register — Per-Item Option Analysis

Formats: **Identity / Evidence / Options / Proposal (non-authoritative) / Execution notes**.

### A. Runtime v2 spine family (8 modules)

- **Identity:** `runtime_loop_v2.py`, `invocation_executor_v2.py`, `invocation_planner_v2.py`, `state_transition_v2.py`, `recovery_v2.py`, `errors_v2.py`, `routing_v2.py`, `persona_gate_v2.py`.
- **Evidence:** dormant since WU-3B (M.2.1 matrix: Test-only); zero production callers (F-2, POST map §1); single-sourced concepts already assimilated (POST map §4); unpinned (F-4); `invocation_planner_v2` retirement collapses the v2 half of R11.
- **Options:** **Retire** — with B/C/J/K as one atomic act (F-1). *Retain* would leave the largest dormant estate in place against a ratified retire-first direction (AD-31) with no evidenced retention case (planning §6 option-iii note). *Retain Pending/Transfer* has no candidate owner — ECOS-D has no dependency on the spine.
- **Proposal:** **Retire.**
- **Execution notes:** delete 8 modules + `__init__` export lines (K); retire b12/b13 + x27 v2 lanes (J); record disposition evidence for ADR-0078 clause-3 mootness. Test impact ≈ 33 dedicated tests + 3 x27 lane constructions + any b12/b13-adjacent parametrisation.

### B. `sealing_v2`

- **Identity:** sealing engine incl. distributed machinery (`sealing_v2.py:153–467`); imports spine types (F-1).
- **Evidence:** dormant in production; consumed by the x27 estate (F-12) — the **highest-coupling candidate**; SC5/E9-adjacent through the test estate only; envelope-sealing concept already authoritative in v1 admissibility + ADR-0094 snapshot authority (POST map §4).
- **Options:** **Retire** (inside the atomic act, after x27 per-file triage). *Retain Pending* until ECOS-D consults on x27 ownership — defensible if authority wants the x27 triage owned elsewhere first. *Transfer* to ECOS-D is coherent only with the x27 estate.
- **Proposal:** **Retire — conditional on the x27 triage (§6 Wave-3 gate).** If authority prefers to decouple ECOS-A from the x27 estate entirely, *Retain Pending with transfer of the x27 triage to ECOS-D* is the coherent alternative.
- **Execution notes:** helper dupes at `sealing_v2.py:13–26` retire with the module. No substrate surface touched.

### C. `distributed_hooks_v2`

- **Identity:** `distributed_hooks_v2.py`; imports nothing internal (leaf of the cluster).
- **Evidence:** dormant (WU-3C F5 erratum); consumed by spine, sealing, b12/b13, x27 estate; v2-named export hazard recorded (E8).
- **Options / Proposal:** as B — **Retire** inside the atomic act (or Retain Pending with B).

### D. `chord/pipeline_v2` package (7 dormant modules + `assembly_lowering.py`)

- **Identity:** `types/lowering/projection/semantic_projection/semantic_enforcement/handoff/errors.py` + `assembly_lowering.py` (post-WU-3D: `ordering.py`, dead `scena_merge.py` already removed).
- **Evidence:** production importers are exactly the two CLI diagnostic surfaces (F-6); persona hard coupling via types (F-7 — package deletion breaks `chorais.persona` package init and therefore `execution/hub.py` imports); `assembly_lowering` is test-only (F-9); compile entry broken-at-input since WU-3A F4 (`lowering.py:104`); package is materially lossy (WU-3A parity matrix); v2-side C1/C2 obligations discharge by removal (planning §3.3).
- **Options:** **Retire** — sequenced after (i) the persona type-binding disposition and (ii) the CLI debug-surface disposition (E). *Retain Pending* only if authority wants the v2 type model preserved as design reference — no evidenced need (the lossless model is ADR-0094/`chord/ir/types.py`).
- **Proposal:** **Retire.**
- **Execution notes:** persona decision required first: (a) re-bind `capability_resolution`/`semantic_enforcement` to lossless L1 types (`chord/ir/types.py`) — small contract-consumption act; or (b) retire the two persona modules with their suites (they are functionally test-only, F-8). Either removes the F-7 blocker. Suites retiring with the package: b24, b32/b321/b341, csafety, fastlane debugger-stability + persona suites only under option (b); assembly h1/h2/defaults-registry under package deletion (their subject disappears).

### E. CLI v2 debug surfaces (Q2 class)

- **Identity:** `chorais debug` command → `run_debug_cli` (`debug_cli.py`; v2 compile fails closed since M.2.1 D-6) and `chorais registry dependencies` → `ChordRunner.debug_plan`/`_parse_ir` (`chord_runner.py:161,198–209` — v2 compile + `DistributedRouter` routing view).
- **Evidence:** WU-3A Q2 classified the v2 compile here as decorative/diagnostic; WU-3B Q2 = diagnostic/migration tooling; WU-3C table proposed Retire (G6); WU-3A Option B analysis counted "broken debugger envelope path" as net-reduction retirement.
- **Options:** **Retire** — remove the v2-compile dependency paths (the `debug` command's envelope path and the `registry dependencies` subcommand), with x141 schema-snapshot act for the `debug` command and debugger-suite retirement. **Retain** — keep as documented diagnostic surfaces per the Q2 ruling precedent (AD-1-style: owned/visible/documented), accepting a permanent v2-compile import in two CLI modules and blocking full pipeline_v2 retirement (D would then retain `compile_scena_ir_v2` + `types` at minimum).
- **Proposal:** **Retire** (consistent with WU-3C's recorded proposal and with full package retirement); *Retain* is the coherent fallback only if authority also retains D.
- **Execution notes:** `debug` command removal trips `test_cli_schema_snapshot_frozen` → snapshot act (evidence-first, Zone C). `registry dependencies` removal expected snapshot-neutral (verify). `chord_runner.py` module itself remains (production caller of `run_chord_source`).

### F. `_fallback_*` orphaned helpers

- **Identity:** `debug_cli.py:262` `_fallback_scena_envelope`, `:284` `_fallback_runtime_envelope`.
- **Evidence:** retained-but-uncalled since M.2.1 D-6 unmask (WU-3A :159; WU-3B :266 "abandoned implementation scaffolding, disposition pending — named G6 candidate"); WU-3C proposed Retire.
- **Options / Proposal:** **Retire** — unambiguous, zero-caller, unpinned, prior G6 catalogue entry.

### G. `compile_scena_ir_v2` (broken compile entry)

- **Identity:** `chord/pipeline_v2/pipeline.py:11`; exported `__init__.py:42`.
- **Evidence:** raises on `CanonicalScena` input (WU-3A F4; `debug_cli.py:255` comment); all callers are the CLI debug surfaces + debugger suites (census C4).
- **Options / Proposal:** **Retire** with D+E. No standalone disposition needed beyond those rulings.

### H. Executor transport surface S7(a) + executor DAG surface

- **Identity:** `scena_executor.py` transport layer — dict→L1 transport-spec lowering (`_normalize_scena`, `_ALLOWED_NODE_TYPES`, `_canonical_node_kind`) and the dict-spec execution-graph model (`_build_execution_graph` output structure).
- **Evidence:** AD-1/D1 ruled it **Transport/Binding Surface** — owned, visible, documented, non-hidden; explicitly *not* contract/semantic/canonical authority; does not violate AO-2/AO-3/AO-5. Live, x112-covered (dark/golden), and `ScenaExecutor` is a **frozen API symbol** (x140/x141). R-I6-2 records `provider-direct`/`memory-only` binding modes as confined here by design.
- **Options:** **Retain** — accept the AD-1 classification as final, close the register row, keep x112 coverage; zero governance ambiguity attaches to it. **Retire** — would remove a live, documented, frozen-API surface; requires x112 suite disposition, x140/x141 frozen-symbol amendment, and re-homing of the transport binding role; no authority ambiguity or ADR-0078 condition motivates it. *Retain Pending/Transfer* — no second owner exists.
- **Proposal:** **Retain** (register row closed with the AD-1 classification recorded as final). Retirement here would trade architectural clarity for purity with no governance gain — contrary to the ECOS-A final safety rule's own logic.

### I. `_build_execution_graph` shim

- **Identity:** `scena_executor.py:537`, private method.
- **Evidence:** zero references anywhere (F-13); file unpinned.
- **Options / Proposal:** **Retire** — dead private method on a live class; trivially reversible; no API change.

### J. b12/b13 suites + x27 v2 lanes

- **Identity:** `tests/unit/test_runtime_loop_v2_b12.py` (22 tests), `tests/unit/test_runtime_errors_v2_b13.py` (11 tests); `test_end_to_end_pipeline_x27.py:427–453` RuntimeLoopV2 lanes.
- **Evidence:** suites exist solely to exercise the dormant spine (F-11). WU-3D test rules forbid preservation tests for dormant implementations.
- **Options / Proposal:** **Retire** with A. The x27 *end-to-end* file itself stays (v1 lanes remain authoritative coverage) — only the v2 lanes are removed.

### K. `runtime/__init__.py` v2 export lines

- **Identity:** lines 257–270 (8 import lines, ~30 names incl. `ProviderInvokerV2`).
- **Evidence:** freeze-neutral (F-5) — v2 names are not in `__all__`, `frozen_modules`, or any freeze assertion; no test imports v2 via package root (census S1).
- **Options / Proposal:** **Retire** with A — the export lines die with the modules they import; x140/x141 remain green by construction.

### L. Consolidation residue (per-item)

| Item | Evidence | Options | Proposal |
|---|---|---|---|
| **L1 — R1: retire `scena/compiled.ExecutionPlan`** | Dead plan family (WU-4 S6/R1); importers = `scena/__init__.py:20–29` + 2 tests (F-18); file **pinned** | Retire / Retain / Transfer | **Retire** — small, evidence-clean; requires programme-close manifest drop (WU-5 `expanded.py` precedent) |
| **L2 — R3/X5: `ExecutionPlan` name collision** | `route_execution_plan.py:68` class named `ExecutionPlan`; live consumer `distributed_router.py` + 3 x27 routing suites (F-17) | Rename to `RouteExecutionPlan` (enact) / Retain / Defer | **Enact rename** — per-item commissionable micro-act; rename-only, no behaviour change; SC5 caution because `distributed_router` is live distributed-adjacent |
| **L3 — R6: formal `never`-kind retirement** | Reserved-but-unused posture (`executable_plan.py:136–140`); sole other consumer `predicate_evaluator.py:56–57`; nothing emits it (F-16) | Enact (remove kind) / Retain-as-reserved | **Enact** per-item — semantics already landed (WU-5/WU-6); note `executable_plan.py` + `predicate_evaluator.py` are pinned → new E3 drift entries, recorded not refrozen |
| **L4 — R7/R8 residue** | Dispatch route singular (WU-7 T1); competing surfaces = `ProviderInvokerV2` (dormant — retires with A) + `ProviderInvocationEngine`/`MemoryInvocationEngine` (D1-ruled transport surface — same family as H) | Fold into A / Standalone | **Fold into A + H ruling** — no standalone act remains |
| **L5 — R10 (MCP homing)** | Satisfied, WU-7 T3 ("R10 remains satisfied, unchanged") | Record | **Record — closed** |
| **L6 — R11/O2 one-planner-one-scheduler** | v2 half (`invocation_planner_v2`) retires with A; live half (planner/scheduler split, `distributed_planner` etc.) is orchestration-scope | Collapse-partial / WU-9 / Standalone enactment | **Collapse v2 half via A**; live-half remainder routes to WU-9/I-5 review (AD-33 sequence) |
| **L7 — D1-extension `_canonical_error` instances** | `tool_invoker.py` ×19, `provider_adapter.py`, `predicate_evaluator.py`, `runtime_loop_observability.py`, `run_chord.py:282` (WU-3D §9; WU-7 §9.3) | Consolidate to `runtime_classes.canonical_error` / Retain / Defer | **Retire (consolidate)** as a bounded per-item act — but note 3 of 5 files are pinned-clean → 3 new E3 drift entries (2 already drifted); schedule last if authority wants the ledger stable through the retirement waves |
| **L8 — helper dupes (distributed/MCP-adjacent)** | `distributed_determinism_scoring:17`, `distributed_envelope_propagation:26`, `mcp/unified_error_mapping:27` (+ `sealing_v2:13–26` retires with B) | Consolidate / Retain Pending | **Retain Pending** — SC5/E9 adjacency; defer to post-WU-9 bounded hygiene or ECOS-D stream |
| **L9 — `orchestration_surface_compatibility.py`** | Live orchestration infrastructure under pinned `orchestration/*` (F-19) | — | **Out of retirement scope** — record for WU-9 (S4 naming/ownership); name is E8-class hazard only |

---

## 6. Retirement Atomicity & Sequencing Proposal

**Atomicity fact (F-1):** spine ×8 + `sealing_v2` + `distributed_hooks_v2` + export lines + b12/b13 + x27 v2 lanes form one import-connected component. Partial retirement leaves broken imports. **One act or none.**

**Proposed waves (each independently reviewable, reversible, suite-green; authority commissions per wave — no omnibus):**

- **Wave 1 — zero-coupling micro-retirements (F, I):** `_fallback_*` helpers + `_build_execution_graph` shim. Unpinned, zero-caller, suite-neutral. Lowest risk; immediate ledger-shrink optics.
- **Wave 2 — pipeline_v2 package (D + E + G):** gated on the persona type-binding decision and the CLI debug-surface ruling; includes debugger/assembly/csafety suite dispositions and the x141 schema-snapshot act (if `debug` command retires).
- **Wave 3 — v2 runtime estate (A + B + C + J + K):** the atomic act. **Gate: x27 per-file triage** — classify all 24 sealing/hooks-referencing files into (i) pure v2-lane coverage → retire, (ii) live-behaviour coverage through a v2 vehicle → rewire to live equivalents (`provenance_chain`, `replay_contract`, `operator_config`) before the act, (iii) mixed → split. Live distributed coverage may not regress (SC2/SC6). This wave discharges the v2-side ADR-0078 C1/C2 obligations (D1/AD-30) and collapses the v2 half of R11.
- **Wave 4 — per-item enactments (L1, L2, L3, L7):** individually commissioned, each with its own evidence note (E3 increments recorded, never refrozen).

Sequencing is authority's; the only hard ordering constraints are: persona decision → Wave 2; x27 triage → Wave 3; and L7 after Wave 3 if ledger stability during waves is preferred.

---

## 7. Governance Closure Effects

1. **ADR-0078:** on Wave-3 completion, the v2 surface no longer exists; clause 3's condition ("until C1–C4 evidenced … pipeline_v2 remains non-authoritative") becomes **moot by non-existence**. Evidence package per act: removed-module inventory, final pre-removal census (this document §4), and post-act suite/gate results. AD-30's executed-path evidence stands independently.
2. **XM8/E3:** v2 estate retirement adds **zero** manifest drift (F-4). L1 and L3/L7 add recorded drift on pinned files (expected-freeze-event class; programme-close owns reconciliation and the eventual deleted-entry manifest drops).
3. **E8 naming:** post-Wave-3, no `*_v2` module remains in `chorais/runtime`; `chord/pipeline_v2` is gone. E8 reduces to the L9 name-hazard note and any ADR-text references (E5 housekeeping).
4. **AO-5 re-verification:** retirement *strengthens* the single-pipeline property — WU-3E AC4/AC6 re-runnable post-waves with a materially smaller dormant inventory.
5. **No refreeze, no manifest modification, no substrate touch** — unchanged standing rules.

---

## 8. WU-9 Interaction (AD-33)

Retirement **does not materially collapse I-4** (orchestration family O1/O4/O5/S4/A6): the orchestration estate (`chorais/runtime/orchestration/*`, `orchestration_surface_compatibility.py`, `execution/governor/orchestration_runtime.py`) shows **zero v2 coupling** (census B3/A1) and is XM8-pinned — it is convergence-scope, not retirement-scope. What retirement does collapse: the v2 half of R11 (L6), the A1-remainder/X1-residual gated obligations (planning §3.3), and the E8 v2-naming workload. WU-9's commissioning review therefore happens against a smaller obligation set but an essentially unchanged orchestration scope — AD-33's caution resolves toward "retire, then commission WU-9 on the shrunk inventory".

---

## 9. Disposition Matrix (authority fills the ruling column)

| # | Candidate | Proposal (non-authoritative) | Gate/condition | **Authority ruling** |
|---|---|---|---|---|
| A | Runtime v2 spine ×8 | Retire | Atomic with B/C/J/K | **RETIRE** — subject to Wave 3 execution authority |
| B | `sealing_v2` | Retire (post-x27-triage) | x27 triage; SC5-adjacent | **RETAIN PENDING** — until x27 triage completes |
| C | `distributed_hooks_v2` | Retire (with B) | x27 triage | **RETAIN PENDING** — until x27 triage completes |
| D | `chord/pipeline_v2` package | Retire | persona binding decision; E ruling | **RETIRE** — following persona rebind (Q3) |
| E | CLI v2 debug surfaces (`debug`, `registry dependencies`) | Retire | x141 schema-snapshot act | **RETAIN PENDING** — until retirement analysis proves no operational value |
| F | `_fallback_*` helpers | Retire | — | **RETIRE** |
| G | `compile_scena_ir_v2` | Retire (with D/E) | — | **RETIRE** |
| H | S7(a) transport + DAG surface | **Retain** (close register row; AD-1 final) | — | **RETAIN — CLOSED.** No further action |
| I | `_build_execution_graph` shim | Retire | — | **RETIRE** |
| J | b12/b13 + x27 v2 lanes | Retire (with A) | — | **RETIRE** — subject to Wave 3/x27 review |
| K | `runtime/__init__` v2 exports | Retire (with A) | freeze-neutral | **RETIRE** — subject to Wave 3 |
| L1 | R1 `scena/compiled.ExecutionPlan` | Retire | pinned; programme-close manifest drop | **RETIRE** |
| L2 | R3 rename `ExecutionPlan`→`RouteExecutionPlan` | Enact (per-item) | SC5 caution (live router) | **ENACT** |
| L3 | R6 `never`-kind retirement | Enact (per-item) | pinned edits → E3 | **ENACT LATER** — post-Wave-3 |
| L4 | R7/R8 residue | Fold into A + H | — | **FOLD INTO RETIREMENT WORK** |
| L5 | R10 | Record — closed | — | **CLOSED** — confirmed |
| L6 | R11/O2 | Collapse v2 half via A; remainder → WU-9 | — | **TRANSFER TO WU-9** — after retirement outcome |
| L7 | D1-extension `_canonical_error` ×5 files | Retire (consolidate), scheduled post-Wave-3 | pinned → 3 new drift entries | **CONSOLIDATE** — post-Wave-3 |
| L8 | Distributed/MCP helper dupes | Retain Pending | SC5/E9 | **RETAIN PENDING** — E9/SC5 boundary |
| L9 | `orchestration_surface_compatibility` | Out of scope — WU-9 record | — | **WU-9** |

*Rulings recorded 2026-10-16 (authority directive, session-log eleventh checkpoint). Wave binding per Q1: spine ×8 + sealing_v2 + distributed_hooks_v2 + b12/b13 + `runtime/__init__` exports + x27 v2 lanes retire together or not at all; x27 triage must complete before Wave 3 execution.*

---

## 10. Findings

1. The retirement stream is **execution-ready in a way no prior ECOS-A stream has been**: the v2 estate is unpinned, freeze-neutral, import-atomic, and consumed only by its own test estate plus two CLI diagnostic surfaces.
2. The **x27 mixed estate** is the single material execution risk — live distributed coverage interleaves with v2 vehicles and must be triaged per file before Wave 3.
3. The **persona package-init coupling** is the single hidden dependency — invisible at grep-of-package level, breaking `execution/hub.py` imports if `pipeline_v2/types.py` is deleted without re-binding.
4. S7(a) and the shim must be ruled **separately** (live/frozen/documented vs zero-reference).
5. The consolidation residue is small, mapped, and per-item commissionable; two items (L1, L3) carry pinned-file E3 costs that are recorded-not-remediated per standing discipline.
6. Retirement completes the ECOS-A authority story: one semantic model, one lowering path, one execution path, one authority chain — with the dormant estate removed rather than explained.

## 11. Open Questions for Authority

1. **Atomic-act authorisation** — is Wave 3 commissioned as one act after the x27 triage, or staged with sealing/hooks transferred to ECOS-D?
2. **x27 triage ownership** — ECOS-A retirement act, or ECOS-D consultation first (E9 boundary)?
3. **Persona binding** — re-bind to L1 types (contract-consumption micro-act) or retire the two persona modules with their suites?
4. **CLI debug surfaces** — Retire (with snapshot act) or Retain-as-documented-diagnostic (Q2 precedent)?
5. **S7(a)** — confirm Retain-and-close, or direct retirement despite the frozen-API/x112 cost?
6. **R6/L3 timing** — accept two new E3 drift entries now, or sequence after the waves?
7. **Execution vehicle** — a commissioned retirement WU preceding WU-9 (AD-33 sequence), or per-wave per-item acts?
8. **ADR-0078 evidence format** — confirm the discharge-by-removal evidence package contents for closure.

## 12. Non-Goals and Constraints Honoured

No retirement executed · no code, test, ADR, spec, or manifest modified · no refreeze · no substrate/HITL-4 surface touched · no authority act taken · E-series non-absorption maintained (AD-25) · all proposals non-authoritative pending per-item ruling (AD-3/AD-15).

*Prepared as the AD-32 E6/G6 Retirement Disposition Checkpoint briefing. Census evidence current as of 2026-10-16.*