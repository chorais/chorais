# Chorais — HITL-3 Batch M — M.0 Cognition Engine & Grammar State-of-the-Union

**Tranche:** Batch M — Grammar Unification & Cognition Engine Integration
**Phase:** M.0 (read-only analysis; no grammar/IR/envelope mutations performed)
**Session:** HITL-3 / Batch-M · `conversation_history/HITL-3/Batch-M/`
**Authoritative session log:** `conversation_history/HITL-3/Batch-M/session-log.md` (§8 = grounding register, §12 = M.0 record)
**Date:** 2026-09-25 · **Author:** Zed (GC) · **Tech lead:** Calum (figurativelycthulhu)
**Status:** COMPLETE — awaiting tech-lead approval to proceed to M.1
**Evidence appendices (kept intact, do not delete):**
`conversation_history/HITL-3/Batch-M/m0-drafts/A-cognition-inventory.md` (M.0.A),
`m0-drafts/B-grammar-drift.md` (M.0.B), `m0-drafts/C-ir-surface-map.md` (M.0.C).

**Governance bindings applied:** M-R1 (grammar gate reopened, Batch-M surfaces only) · M-R2 (cluster grammar absorbed) · M-R3 (no duplication of IR/grammar entities) · C-Q1 (conceptual IR names map-and-extend unless proven gap) · C-Q3 (persona grammar frozen except reconciliation-required mutation) · M-S1 (no full-suite execution by GC).

**Citation convention:** `chorais/<path>:<line>` relative to repo root; the leading
`chorais/` is the root-directory name convention. `.wt-prek/` (stale pre-commit
worktree), `.venv*`, `__pycache__`, `graphify-out/` are excluded as non-authoritative.
`UNKNOWN` marks claims that could not be verified.

---

## 0. Executive Summary

M.0 is a three-stream read-only analysis (cognition inventory, grammar drift, IR
surfaces) grounded entirely in the live tree. **No halt clause was triggered.** All
discovered discrepancies are ratification-class or work-class, not phase-blocking.

### 0.1 Headline findings — Cognition Engine (M.0.A)

1. **The `cognition/` package is architecturally orphaned from the chorais runtime.**
   Zero imports from `chorais/runtime/`, `ensemble/`, or ECOS/Persona surfaces; the
   live persona/runtime stack (CIET-2.10 locks) never routes through `cognition/`.
   Only 5 import sites exist repo-wide, all CLI/helper-tier, none wired.
2. **All three cognition CLI routes are unwired.** `setup_cognition_commands` /
   `setup_cognition_standalone_commands` / `execute_cognition_command`
   (`chorais/cli/cognition_commands.py:176,215,252`) and `register_cognition_subcommand`
   (`chorais/cli/cognition_integration.py:59`) have zero importers;
   `chorais/cli/main.py` has zero cognition references; no `cognition` console script
   in `chorais/pyproject.toml:22-27`.
3. **`chorais/cli/cognition_integration.py` is fully mocked** — placeholder run
   results, fake trace timestamps, hardcoded registry, replay always
   `trace_hash_match: True` (`:243-419`).
4. **The engine exists twice.** `cognition/engine/__init__.py` is a parallel stub
   universe (34 `NotImplementedError` sites, duplicated models/subsystems) beside a
   real facade (`engine/runtime.py:36`), a real 12-stage orchestrator
   (`engine/orchestrator.py:35-417`), and 10 real subsystem engines.
5. **The CEIT-1.x structural pipeline is broken mid-chain**: normalisation (1.7)
   returns `{}` (`cognition/normalisation/provider_normaliser.py:231`); adapter (1.6)
   and invocation (1.5) delegate to injected callables — no stage reaches a provider.
6. **Envelope grammar zoo**: NATOS v1 + NATOS v2 + cognition EE-1.0 + ECE-1.0 +
   RDE-1.0 + PWIV-1.0 coexist; the two integration layers use different NATOS
   versions (v1 in `cognition_integration.py:16`, v2 in `cognition_commands.py:18-20`).
   **NATOS v2 hardcodes `metadata.deterministic: True`**
   (`chorais/natos/natos_envelope_v2.py:196`).
7. **Subpackage count finding**: the directive says 44 subpackages; the live tree
   has **43** subpackages + `execution_integration.py` (errata §5.2). Classification:
   **real 37 · partial 3** (`adapter`, `invocation`, `engine`) **· stubbed 1**
   (`normalisation`) · mocked-stubbed 0 · spec-only 0.
8. **Systematic doc drift**: 14 subsystem modules carry stale "all bodies raise
   NotImplementedError" skeleton docstrings over real bodies; all five
   `docs/design/chorais/cognition-engine-*.md` docs self-report "CCE is not yet
   implemented" while partial implementations + 130 test files exist.
9. **Test coverage is unit-shaped, not integration-shaped**: 130 test files; no test
   executes `CognitionEngineRuntime.execute` end-to-end; dead CLI routes have zero
   direct tests; `test_e2e_pipeline.py` self-declares it enforces nothing (`:4-6`).

### 0.2 Headline findings — Grammar (M.0.B)

1. **101 drift rows** between `spec/chord.ebnf` (736 lines, 219 rules) and
   `chord/grammar/Chord.g4` (1,208 lines, 194 parser + 123 lexer rules):
   **benign 78 · breaking 19 (4 exercised / 15 latent) · structural 3 · semantic 1**
   (non-benign = 23).
2. **Root cause of the whole breaking class**: G4 `mapKey` excludes 16 EBNF-reserved
   words (incl. `timeout`) while EBNF `Identifier`/`ReferencePart` never excludes
   reserved spellings — EBNF-as-written accepts all 61 reserved words wherever
   `Identifier` is used; G4 accepts none outside `mapKey`'s whitelist. Additionally
   **41 G4-only reserved words** (incl. all persona field names) cannot be
   IDENTIFIER anywhere in G4 but are legal per EBNF. (Envelope-grammar finding:
   ratification item R-4, §8.2.)
3. **Exactly one divergence inside the frozen persona baseline**: `identityField`
   (EBNF `Map`, ebnf:167 vs G4 `value`, g4:86-88) — ratification item (C-Q3).
4. **Zero post-K/L grammar drift** (all Batch-L changes were test-side; G4 blob
   unchanged across K-closure commits; hashes clean). **Zero NATOS grammar surface**
   exists — "Envelope grammar" (M-R1) has no artefact to reconcile (ratification
   item R-4, §8.2).
5. **Canonical artefact contract (recommended)**: EBNF = language spec; G4 body of
   truth = the static generator's inline `grammar_text`
   (`scripts/generate_chord_g4_from_spec.py:30`), hash-pinned byte-identical to the
   shipped G4. Two dead dynamic emitters (`ebnf_to_g4.py`,
   `generate_chord_g4_from_spec_dynamic.py`) are live clobber hazards — retire in M.1.
6. `reconcile_grammar.py --check` **PASSES** today (131 G4 literals / 104 EBNF word
   keywords) but is keyword-only — PASS is necessary-not-sufficient; structural
   checks are an M.1 work item.

### 0.3 Headline findings — IR (M.0.C)

1. **~215 named IR/dataclass surfaces across 6 domains** (`chord/ir` 78 + companions,
   `pipeline_v2` 25, `natos` 12, `runtime` ~55, `scena` ~40, cognition 16).
2. **Two ruled duplicate pairs are distinct-semantics-same-name** (worst class):
   `PersonaIR` ×2 and `AssemblyIR` ×2 (types.py authored grammar IR vs
   `pipeline_v2/assembly_lowering.py` H.1 lowering records; shared fields: `name`
   only). Rename, do not merge (M-R3).
3. **The 19-dataclass V2 shadow family** (`pipeline_v2/types.py`) projects the
   authoritative stage/invocation/transition/scena shapes with fidelity loss and
   intra-file `Effective*` ≡ base identity copies — largest M.2 unification surface.
4. **C-Q1 verdict: 0 of 4 conceptual names are gap-justified — all MAP-AND-EXTEND.**
   CognitionIR → `PersonaIR.cognition`/`ClusterIR.cognition` + `PersonaModel`/
   `ClusterModel`; RuntimeIR → `CanonicalScena` + `PredicateIR`/`ExecutablePlan`;
   ProviderIR → `ProviderConfigIR` + `ProviderRegistryRecordV1`/`ProviderBindingEnvelopeV1`;
   ProvenanceIR → `ValueIR.provenance` + `ProvenanceBundle`/`CertificationProvenanceChain`.
5. **Additional same-name collisions**: `NatosEnvelopeType` (v1/v2 divergent enums),
   `GovernanceContext` ×2, `ExecutionContext` ×2, `CanonicalError` ×2
   (dataclass vs TypedDict), `GovernanceValidationError` ×2,
   `RuntimeTransition` ≡ `TransitionIR` (field-identical re-declaration),
   `ProviderRegistry` ×3.
6. **9 stage representations** across the lifecycle with drifting identity-key
   naming, and **3 predicate vocabularies** (goto/when/on_error ↔
   default/conditional/error/always ↔ always/conditional/error/never).
7. **Round-trip status**: the L-Q1 g26 residual (stage-key asymmetry) is **resolved
   and suite-validated at the L6 baseline** (17,435 passed / 0 failed); a **latent
   assembly-raising gap** remains (assemblies absent from raised output; g26
   compares scenas only).

### 0.4 Verdict

M.0 closes with all templates filled, all evidence catalogued, and the grounding
register (session log §8) updated. **Request: tech-lead approval to proceed to M.1**
(unified grammar model). Ratification items requiring tech-lead sign-off are listed
in §8.2; none blocks M.1 start.

---

## 1. Method, Scope & Evidence Basis

- **Mode:** strictly read-only. No grammar, IR, envelope, or test mutations. No
  tests executed, no ANTLR run (per M.0 directive + M-S1).
- **Streams:** three parallel sub-analyses (drafts A/B/C, preserved as evidence
  appendices), unified here. Draft A = cognition inventory; Draft B = grammar drift;
  Draft C = IR surfaces.
- **Tool runs performed (all read-only):** `shasum -a 256 spec/chord.ebnf`
  (`794f8265…` — matches `Chord.g4:4` embedded `spec_sha256` and
  `ast_model_v2.json` `spec_sha256`); `python3 scripts/reconcile_grammar.py --check`
  → PASS; in-memory comparison of the static generator's inline `grammar_text` vs
  shipped `Chord.g4` → byte-identical; `git log`/`git cat-file` commit archaeology
  on grammar artefacts; `git branch -a` (only `main`; no live CEIT branches);
  directory listings and repo-wide greps for import/wiring surfaces.
- **Exclusions:** `.wt-prek/`, `.venv*`, `__pycache__`, `graphify-out/`.

## 2. M.0.A — Cognition Engine State-of-the-Union

### 2.1 Architecture verdict

The Cognition Engine is an **adjacent implementation, not the runtime substrate**.
The live persona/runtime execution path (PersonaBundleLoader → PersonaExecutor →
DeterministicRuntime → ECE, locked in CIET-2.10) does not route through
`cognition/`; the CEDC charter's claim that "all higher-level systems … depend on
its determinism" (`docs/design/cognition/cognition-engine-determinism-charter.md:5-7`)
is aspirational, not observed. M.3 integration is therefore wiring work, not
refactoring of an existing substrate.

### 2.2 Template A — Cognition Artefact Inventory

#### 2.2.1 CEIT / CIET document artefacts

**Git facts (verified):** the repo has only `main` (+`origin/main`); no CEIT
branches survive as branches. CEIT history lives on `main` as docs, session logs,
and machine ledgers (`docs/CEIT-*`, `docs/audits/CEIT/`,
`docs/design/cognition/ledger.json` covering CEIT-2.1→2.6.V2,
`conversation_history/CIET-2.9*/`, `conversation_history/CIET-2.10/`).

| Artefact | Location | Type | Status | Notes | Required Action (M.1+) |
|---|---|---|---|---|---|
| CEIT tranche ledger (32 tranches CEIT-2.1→2.6.V2, all `status: complete`, `result: success`, test counts recorded) | `docs/design/cognition/ledger.json` | machine ledger (JSON) | **active** | Entries e.g. CEIT-2.5.0 210 tests (L59-106); CEIT-2.6.V2 ovc2 (L1592-1645). Ledger stops at 2.6 — no entries for 2.7/2.8 tranches | Reconcile ledger with docs for 2.7.0/2.7.1/2.8.5.4/2.8.10 (reports exist, no ledger entries) |
| CEIT-2.8.10 Runtime Performance Certification Implementation Report | `docs/CEIT-2.8.10-IMPLEMENTATION-REPORT.md` (373 lines) | implementation report | **implemented & active (code location UNKNOWN)** | "successfully implemented as a comprehensive Runtime Performance Certification Engine" (L1-6) | Locate the 2.8.10 code; verify against inspection report |
| CEIT-2.8.5.4 Mesh Stress Testing & Chaos Implementation Report | `docs/CEIT-2.8.5.4-IMPLEMENTATION-REPORT.md` (494 lines) | implementation report | **implemented (frontend+backend ~2,800 LOC, "COMPLETE" 2026-03-27); code location UNKNOWN** | L1-8 | Map to dashboards/ code; note date anomaly (March 2026 predates July 2026 tranche logs) |
| CEIT-TEST-0.1 Full Test Suite Drift Report | `docs/CEIT_TEST_0_1_FULL_REPORT.md` (323 lines) | drift analysis report | **implemented & active (analysis artefact)** | Generated 2026-07-16T10:04:40 — same timestamp embedded in `tests/results/CEIT/2.9.23/CEIT_TEST_0_1_SUMMARY.json` (`generated_at`) | Treat docs+JSON as one artefact pair; 16 HIGH / 17 MEDIUM drift files flagged |
| CEIT-2.7.0 Implementation Summary (5 distributed substrate modules + specs) | `docs/implementation-summary-ceit-2.7.0.md` (298 lines) | implementation summary | **partial / code location UNKNOWN** | "Phase 1 implementation files created" (L3-5) | Locate the 5 substrate modules; confirm implemented vs spec-only |
| CEIT-2.7.1 Distributed Modules Audit | `docs/audits/CEIT/CEIT-2.7.1-DISTRIBUTED-MODULES-AUDIT.md` (659 lines) | audit | **active audit artefact** | Scope: `runtime/` and `cognition/` (L1-5) | Use as evidence base for M.2 unification |
| CEIT-2.8.10 Deep Inspection Report | `docs/audits/CEIT/CEIT-2.8.10-INSPECTION-REPORT.md` (933 lines) | inspection | **active** | Focus: performance UI routes, distributed routing (L1-5) | Cross-check dashboards/ |
| CEIT-2.8.5.4 Completion Report | `docs/audits/CEIT/CEIT-2.8.5.4-COMPLETION-REPORT.md` (370 lines) | completion report | **implemented ("INFRASTRUCTURE COMPLETE", 99 tests passing, 2026-03-27)** | L1-5 | Verify 99 tests still present |
| CEIT-TEST-0.1 Diagnostic Report | `docs/audits/CEIT/CEIT_TEST_0_1_DIAGNOSTIC_REPORT.md` (569 lines) | diagnostic | **active** | Same drift analysis, deeper (2026-07-16T10:05:38) | Merge findings into M.0 report |
| CEIT-2.5.x/2.6.x session logs (23 files: 2.5.0→2.5.14, 2.6.0→2.6.5, 2.6.3.V1, 2.6.V2) | `docs/conversation_history/2026-07-13-*.md` + `2026-07-14-*.md` | session logs | **implemented & active (historical evidence on main)** | Exactly 23 files verified by listing; dates 2026-07-13/14 | Keep as provenance; index in tranche index |
| CEIT_TEST results JSONs | `tests/results/CEIT/2.9.23/{CEIT_TEST_0_1_SUMMARY.json, ceit_test_report.json}` | machine results | **active** | 1,522 test files / 21,008 cases; tranche_distribution Cognition:131, Unclassified:539 | Re-run classification to shrink "Unclassified" |
| CEIT 2.9.25 results dir | `tests/results/CEIT/2.9.25/.gitkeep` | empty dir | **empty-shell** | Only `.gitkeep` | Populate or remove (ratification R-6) |
| CIET-2.9 cognition-engine integration tests (21 tranche dirs 2.9.1-2.9.21 + final/summary/index/audit reports) | `conversation_history/CIET-2.9_cognition-engine-integration-tests/` (37 entries) | system-test flight evidence | **implemented & active** | `CIET-2.9-Final-Report.md`: "22/22 passed, Pass Rate 100%, 2026-08-20, production-ready for RC Freeze" (L1-11) | Note: these test the **chorais runtime** (Persona/Scena/Runtime locks), not the `cognition/` package — naming conflation risk (ratification R-2) |
| CIET-2.10 lock tranches (session logs + technical blueprints + reconciliation) | `conversation_history/CIET-2.10/` (74 files) | freeze/lock evidence | **implemented & active** | Reconciliation doc: 27/27 core tests pass, 22 canonical hashes locked; deferred: cross-engine integration tests, determinism safeguards, distributed consensus (L1-25) | Feed deferred items into Batch M scope |
| **CEIT vs CIET naming divergence** | docs use `CEIT-2.x` for implementation tranches; `CIET-2.9/2.10` for system-test/lock tranches; `cognition/e2e_envelope` docstrings use "CEIT-2.5.x" | naming | **finding** | Two expansions coexist (exact expansions not documented — UNKNOWN) | Canonicalize in glossary (ratification R-2) |

#### 2.2.2 Cognition Engine code artefacts

| Artefact | Location | Type | Status | Notes | Required Action (M.1+) |
|---|---|---|---|---|---|
| Cognition↔chorais execution integration (Phase 8B.9) | `cognition/execution_integration.py` | integration pipeline | **active** (real code) but **unwired** (only importer `chorais/cli/cognition_commands.py:17` is itself unwired) | 5-stage pipeline + 6 handlers (trace/profile/replay/determinism/lineage/distributed) `:303-464`; registry `get_cognition_registry` `:503` | Decide: wire into chorais CLI or fold into M.2/M.3 unification |
| Engine canonical stub contract | `cognition/engine/__init__.py:1-516` | contract stubs | **stubbed / spec-only core** | "implementations are stubs" `:7-8`; 34 NotImplementedError sites; `CognitionEngineRuntime.execute` raises `:492-513` | Reconcile with `engine/runtime.py` facade; pick one CognitionEngineRuntime (M.2) |
| Engine contract models | `cognition/engine/contracts.py:1-177` | data models | **active** | Authoritative ref: `docs/design/chorais/cognition-engine-api.md:4-5` | Keep as canonical; delete `engine/__init__.py` duplicates |
| Engine exceptions | `cognition/engine/exceptions.py:14-165` | exception hierarchy | **active** | 19 exception classes | — |
| Engine runtime facade | `cognition/engine/runtime.py:36-163` | facade | **active** (works over real subsystems) | Self-wires 10 subsystems `:54-63`; `main()` delegates to `cognition.cli.main` `:166-169` | — |
| Orchestrator (12-stage pipeline) | `cognition/engine/orchestrator.py:35-417` | orchestrator | **active** (stale "MVP no logic" docstring `:52-55`; bodies real) | Calls validator/hooks/memory/behaviour/weights/consensus/metadata/trace | Fix docstring; add end-to-end test |
| Registry (resolve + chord adapter) | `cognition/registry/resolve.py:44-317`, `chord_adapter.py:136-183` | resolver | **active** | Only cognition surface imported by chord (via `chord/cli_helpers/persona_resolver.py:15`); that resolver itself has no production callers (only `tests/test_hitl_3_batch_a_persona_resolution.py:7`) | Wire persona_resolver into chord CLI or park it |
| Router (CEIT-1.4) | `cognition/router/provider_router.py:8-145` | provider router | **active** (in-package only; no runtime registry feed) | — | — |
| Replay (RDBC 1.0) | `cognition/replay/*.py` (5 modules, ~1,180 lines) | replay determinism | **active** (cognition-scoped) | Drift detectors + RDE envelope + EE-1.0 logs | Overlap-check vs ODE drift quantifier |
| Provider (clients + PEC 1.0) | `cognition/provider/*.py` (16 modules) | LLM clients + error contract | **active**; `local.py` offline echo by default | `openai.py:20-40` real HTTP; dispatcher `:16-70` env-driven | Decide single provider stack vs chorais runtime's own (M.3) |
| Trace (engine + model) | `cognition/trace/engine.py:17-141`, `model.py:8-95` | deterministic trace | **active** | SHA-256 event hashes, canonical finalize `:76-138` | — |

#### 2.2.3 `docs/design/cognition/` contract cross-check (21 files)

| Artefact | Lines | Self-reported status | Cross-check vs code | Verdict |
|---|---|---|---|---|
| `ledger.json` | 1,645 | machine ledger, 32 tranches all complete/success | matches tests/cognition tree (130 test files) | **implemented & active** |
| `intake.md` | 2 | "# CEIT-1 Intake Prompt / placeholder" | `tests/cognition/test_fastlane_compliance.py:13-17` searches for it | **spec-only (placeholder)** |
| `verify.md` | 2 | "# CEIT-1 Verification Prompt / placeholder" | consumed by fastlane tests | **spec-only (placeholder)** |
| `cognitive-execution-contract.md` (CEC 1.0) | 68 | deterministic/replayable execution steps | analogues in `engine/orchestrator.py` + `runtime_orchestration/ele_*`; no direct CEC module | **partial** |
| `cognitive-input-contract.md` (CIC 1.0, Final) | 208 | canonical input envelope | consumed by `renderer/*`, `crc_assembler`, `test_contract_compliance_x11x.py` — no runtime producer | **implemented (package-scoped), orphaned** |
| `cognitive-memory-contract.md` (CMC 1.0) | 34 | memory extraction rules | extended by MESC 1.0 (`memory/memory_item_schema.py:16-62`) | **implemented-extended (superseded by MESC)** |
| `cognitive-persona-contract.md` (CPC 1.0) | 47 | persona metadata semantics | `persona/model.py:27` + CEPS modules; chorais runtime uses its own PersonaBundleLoader | **partial (parallel persona systems)** |
| `cognitive-replay-contract.md` (CRC-R 1.0) | 19 | replay requirements | implemented via `replay/*` + `tooling/tool_result_replay.py` | **implemented** |
| `cognitive-response-contract.md` (CRC 1.0 Final Locked) | 173 | canonical output envelope | `crc/crc_assembler.py:13`, `crc/execution_wrapper.py:23`, `validator/crc_validator.py:9` + tests | **implemented** |
| `cognitive-safety-contract.md` (CSC 1.0) | 20 | risk/confidence/dissent fields | fields in CRC assembler; escalation in `tooling/tool_result_safety.py`, `invariants/safety_invariants.py` | **implemented (thin doc, extended by lattice)** |
| `cognitive-semantic-contract.md` (CEIT-2.1) | 70 | semantic layer table over CEIT-1 | no direct code; governance doc (`analysis/contract_consistency_checker.py:8`) | **spec-only (governance doc)** |
| `cognitive-tooluse-contract.md` (CTC 1.0) | 23 | tool invocation structure | extended by CTC-R 1.0 `tooling/*` | **implemented-extended** |
| `safety-lattice-contract.md` (CEIT-2.3) | 101 | 4-level lattice, escalation/override tokens | partial enforcement in `tooling/tool_result_safety.py:42-207` + invariants | **partial** |
| `execution-envelope-contract.md` (EE-1.0, Final Locked) | 254 | governance wrapper, audit-ready | EE logging pervasive in cognition + `crc/replay_envelope.py:17`; **collides with NATOS v1/v2 in chorais** | **implemented (cognition side) — grammar duplication** |
| `execution-layer-enforcement-contract.md` (ELEC 1.0) | 1,089 | header `Status: DESIGN` (L5) | code exists: `runtime_orchestration/ele_*` 6 modules + `memory/memory_runtime_integration.py:237` | **implemented — doc status stale** (ratification R-3) |
| `cognition-engine-determinism-charter.md` (CEDC 1.0) | 209 | constitutional determinism invariants | enforced in `runtime_orchestration/ode_*` + `tests/cognition/test_determinism_regression.py:1-16` | **implemented (partial)** |
| `contract-hardening-plan.md` (CEIT-2.4.3) | 821 | `Status: DESIGN-ONLY` (L4-5) | its 13 gaps executed as CEIT-2.5.x per ledger.json | **spec-only → superseded by execution** |
| `gap-to-prompt-mapping-governance-impact.md` (CEIT-2.4.3) | 391 | G1-G13 mapping table | same as above | **spec-only → superseded** |
| `persona-behavioural-invariants.md` (CEIT-2.2) | 63 | identity/behaviour-state/intent invariants | `behaviour/engine.py:30`, `persona/persona_state_*`, `invariants/persona_invariants.py:13` | **implemented** |
| `runtime-enforcement-flow-failure-modes.md` (CEIT-2.5) | 529 | execution flow + failure modes | `runtime_orchestration/ele_*/ode_*` failure handlers | **implemented** |
| `tool-invocation-behavioural-contract.md` (CEIT-2.4) | 64 | tool intent/schema/context invariants | `tooling/tool_result_classifier.py:27`, `invariants/tool_invariants.py:13` | **implemented** |

**Related design set** (cross-ref from code): `docs/design/chorais/cognition-engine-api.md`, `cognition-engine-folder-structure.md`, `cognition-engine-integration.md`, `cognition-engine-mvp-plan.md`, `persona-cognition-engine.md` — all five self-report "**CCE is not yet implemented**" in their Runtime Implementation Status headers while `engine/runtime.py` + orchestrator + subsystems exist and are tested. Spec status lines are stale (ratification R-3).

### 2.3 Top-layer integration map (`from cognition` / `import cognition` in chorais/ + chord/)

| Import site | What it imports | Flow | Verdict |
|---|---|---|---|
| `chorais/cli/cognition_commands.py:17` | `cognition.execution_integration.get_cognition_registry` | file-analysis commands → semantic pipeline → NATOS v2 | **real flow, dead route** (module never imported by main.py) |
| `chorais/cli/cognition_integration.py:37,50` | `cognition.engine.runtime.CognitionEngineRuntime`, `cognition.engine` | lazy runtime load; then returns placeholder dicts | **mocked + dead route** |
| `chord/cli_helpers/persona_resolver.py:15-20` | `cognition.registry.resolve` (incl. private `_version_candidates`, `_persona_key_candidates`) | persona SemVer shortname resolution | **real code, no production callers** (only `tests/test_hitl_3_batch_a_persona_resolution.py:7`) |
| `chorais/natos/natos_envelope_v2.py` (chorais-owned) | n/a — consumed by `cognition_commands.py:18-20` and `unified_executor.py` | envelope emission | **real** |
| `cognition/registry/resolve.py:1-…` | `chord.stdlib.loader`, `chord.ir.*`, `chorais.scena.*`, `chorais.core_identity` | cognition → chorais/chord inward integration | **real** |
| `cognition/ui/cli.py:8` | `chord.cli_helpers.output_system` | UI output formatting | **real** |
| `cognition/debugger/adapter.py` / `bridge.py` | `chorais.runtime.runtime_classes`, `chorais.runtime.runtime_debugger_v1` | trace ↔ runtime debugger bridge | **real** |

**ECOS / Persona / runtime verdict:** no module under `chorais/runtime`,
`ensemble/`, `presence/`, or ECOS surfaces imports `cognition` at all (repo-wide
grep over `chorais/ ensemble/ chord/` returned only the sites above). See §2.1.

### 2.4 Template B — Cognition CLI Flow Map

Command: `cognition <run|explain|inspect>` · Entry: `chorais/cli/cognition_commands.py`

**Nominal flow (as designed):** 1. CLI → Parser → 2. Parser → CognitionSemanticPipeline /
registry handler → 3. Pipeline → NATOS v2 envelope → 4. Envelope → Execution/Mock.

#### Route registry (as defined vs as wired)

| Route | Defined at | Wired into a live parser? | Evidence |
|---|---|---|---|
| `chorais cognition run\|explain\|inspect <file>` + standalone `cognition run\|explain\|inspect <file>` | `chorais/cli/cognition_commands.py:176-245` (`setup_cognition_commands`, `setup_cognition_standalone_commands`) | **NO — dead code.** Repo-wide grep for the three setup/execute functions matches only their own definitions | grep: only `cognition_commands.py:176,215,252` |
| `execute_cognition_command` (NATOS v2 emission) | `chorais/cli/cognition_commands.py:252-298` | **NO — never imported** | same grep |
| `chorais cognition run\|explain\|inspect\|trace\|replay` (query-style) | `chorais/cli/cognition_integration.py:59-226` (`register_cognition_subcommand`) | **NO — dead code**, handlers mocked (below) | grep: only `cognition_integration.py:59` |
| `cognition run` (engine CLI) | `cognition/cli/main.py:174-205` | **YES** via `python -m cognition.cli` (`cognition/cli/__main__.py:1-5`) — but **no console script** in `pyproject.toml:22-27` (scripts: chord, chord-sanity, chord-test-all, chorais, chorais-web) | pyproject read |
| `python -m cognition.ui` / `python -m cognition.simulation` | `cognition/ui/__main__.py:1`, `cognition/simulation/__main__.py:1` | YES (module entry points) | — |
| `chorais` CLI surface | `chorais/cli/main.py:138` subparsers: run, workspace*, exec-scena, validate-chord, debug, trace (timeline/stream/inspect/filter), profile, distributed, replay, determinism, lineage, validate, abyss*, registry*, governance*, sutarti, web, presence | **No `cognition` subcommand registered anywhere in main.py** (grep "cognition" → 0 hits) | main.py read + grep |

#### Flow per command

**A. `python -m cognition.cli run [--provider X] [--persona …] [--cluster …] [--query …]` — REAL path (code-complete; not executed per M-S1):**
1. `cognition/cli/main.py:174-205` parser (`--provider` choices incl. openai/azure/local/gemini/claude/ollama/vllm `:180-184`; global flags via `chorais/cli/argparse_utils.py:28` with local fallback `:26-37`).
2. `run()` `:100-131`: `CognitionEngineRuntime()` → `resolve_persona_reference`/`resolve_cluster_reference` (`cognition/cli/resolve.py:13-38` → `cognition/registry/resolve.py:289`).
3. `runtime.execute` → `cognition/engine/runtime.py:77-96` → `orchestrator.execute` (`orchestrator.py:84-121`, 12 stages) over **real** subsystems (io/trace/behaviour/weights/consensus/metadata/hooks/memory/governance all implemented).
4. Selects persona, builds persona prompt (`main.py:77-97`), invokes LLM client (`:140-141`) — real HTTP clients (`provider/openai.py:20`), offline echo for `local` (`provider/local.py:17-19`).
5. Truncation detection (`provider/truncation.py:22`) + plain-text prints `:163-170`. **No NATOS envelope emitted on this path** (uses `print`).
Verdict: **real**, modulo unrun.

**B. `chorais cognition run\|explain\|inspect <file>` (Phase 8B.10) — REAL code, UNWIRED route, missing flag wiring:**
1. Handlers `chorais/cli/cognition_commands.py:28-169`: read file → `get_cognition_registry().get_handler("trace")` for **run** (`:47-61` — `run` reuses the **trace** handler; profile/determinism/lineage/distributed handlers are dead weight) or fresh `CognitionSemanticPipeline` for explain/inspect (`:95-109`, `:143-157`).
2. `execute_cognition_command` `:252-298`: handler result → `get_natos_envelope_v2(execution_id=args.execution_id, namespace=…, envelope_type=NatosEnvelopeType.LANGUAGE_EXPLAIN)` → `envelope.runtime_result = result` → `set_governance(pass\|fail, "none", "ok")` → `format_envelope` (`chorais/cli/envelope_formatter.py:380`).
3. Envelope emission is **REAL** (`natos_envelope_v2.py:375-386` factory; canonical dict/sort/hash `:208-296`) — but `args.envelope_version/namespace/execution_id` are never added by the cognition subparsers (`:191-212` add only `file`); they would only exist if a parent parser provided them. Since the route is never registered, this is **UNKNOWN at runtime / latent AttributeError**.
Verdict: **unwired (dead) + real code + missing flag wiring**.

**C. `chorais cognition run\|explain\|inspect\|trace\|replay` (integration layer) — MOCKED-STUBBED, UNWIRED:**
- `handle_cognition_run` returns hardcoded `"Cognition query execution placeholder"` (`chorais/cli/cognition_integration.py:243-250`) after pointlessly instantiating the real runtime `:241`.
- `handle_cognition_explain` returns fixed 4-stage fake steps `:290-299`; `handle_cognition_inspect` returns hardcoded persona/cluster/provider registry data `:327-341`; `handle_cognition_trace` returns fake fixed-timestamp events `:376-386`; `handle_cognition_replay` always returns `replay_status: complete, trace_hash_match: True` `:413-419`.
- Uses NATOS **v1** types (`from chorais.natos import NatosEnvelopeType` `:16`; `OUTPUT_JSON`/`REGISTRY_INSPECTION` exist only in v1 enum `chorais/natos/natos_envelope.py:73,79,52`).
Verdict: **mocked-stubbed + dead**.

**D. `chorais trace\|profile\|replay\|determinism\|lineage\|distributed` (B3 Trace Viewer v1 / Profiler v1 etc.) — REAL, envelope-based, no cognition involvement:** registered `chorais/cli/main.py:397-489`; none import cognition (repo grep: only 3 chorais files import cognition at all). The `execution_integration.py` docstring "Integrates the cognition inference engine into: trace, profile, replay, …" (`execution_integration.py:3-5`) is **aspirational/stale**.

**NATOS v2 envelope (`chorais/natos/natos_envelope_v2.py`):** real, complete dataclass with `natos_version/envelope_version/envelope_type/execution_id/trace_id/namespace/engine_id/llm_providers/metadata/fragment_versions/abyss_refs/governance/runtime_result/source_file` (`:137-181`); `get_natos_envelope_v2` factory `:375-386`; `NatosEnvelopeType` 9 values `:32-42`; deterministic `to_canonical_hash` `:293-296`; YAML fallback `:260-291`. Caveats: `metadata.deterministic` hardcoded `True` `:196` regardless of actual determinism; `cli_version` from env `:203-206`.

#### Integration points checklist

| Integration point | Status |
|---|---|
| `get_cognition_registry` "trace" handler (`execution_integration.py:503-514`) | real code; consumed only by unwired `cognition_commands.py:47` |
| `CognitionSemanticPipeline.initialize/execute` (`execution_integration.py:85-296`) | real (heuristic stages); consumed by unwired handlers + explain/inspect |
| `chorais/cli/main.py` wiring of `setup_cognition_commands` / `setup_cognition_standalone_commands` / `execute_cognition_command` | **MISSING** (0 grep hits in `chorais/cli/main.py`) |
| Standalone `cognition` console script in `pyproject.toml` | **MISSING** (`chorais/pyproject.toml:22-27`) |
| `unified_executor` CLIExecutor (NATOS v2 wrapping, `chorais/cli/unified_executor.py:25-80`) | real; mentions cognition as a `cli_name` `:38` but no cognition caller found |

**Missing paths:** main.py wiring (0 hits); console script; any test covering routes B or C; e2e `CognitionEngineRuntime.execute` test.

### 2.5 Template E — Cognition Subpackage Classification

Status vocabulary: **real** = implemented logic exercised by tests/runtime;
**partial** = some real logic + placeholder/stub paths; **stubbed** = declared/actual
no-logic; **spec-only** = contract text only; **mocked-stubbed** = hardcoded fake results.

| # | Subpackage | Purpose | Current functionality (code truth) | Status | Dependencies (imports) | Drift / duplication risk |
|---|---|---|---|---|---|---|
| 1 | `adapter` | CEIT-1.6 provider adapter layer | Validation + deterministic error plumbing; actual provider invoke is a placeholder requiring an injected callable `adapter` from registry config | **partial** | stdlib only | Duplicates invocation concerns with `invocation/` and real HTTP clients in `provider/`; `cognition/adapter/provider_adapter.py:95-100` "Invoke adapter (placeholder logic)" |
| 2 | `analysis` | Cross-contract consistency + placeholder scanning | Real static analyzers: `validate_contract_consistency` (`cognition/analysis/contract_consistency_checker.py:8`), `scan_codebase_for_placeholders` (`cognition/analysis/placeholder_gap_detector.py:8`) | **real** | stdlib | Self-referential: the placeholder detector scans the repo that itself contains the stubs it would flag (U6) |
| 3 | `behaviour` | Behaviour-mode evaluation for personas | Real pre/post execution behaviour evaluation, returns state dicts | **real** | `cognition.engine.contracts`, `cognition.engine.exceptions` | Stale skeleton docstring claims "All method bodies must raise NotImplementedError()" while bodies are real (`cognition/behaviour/engine.py:26` vs `:30-120`) |
| 4 | `cli` | Standalone cognition CLI (`cognition run`) | Real argparse CLI: builds `CognitionEngineRuntime`, resolves persona/cluster refs, executes, calls LLM client, truncation warn (`cognition/cli/main.py:100-171`) | **real** | `cognition.engine.*`, `cognition.provider.*`, `cognition.cli.resolve`, `chorais.cli.argparse_utils` (try/except fallback `:17-37`) | Command name `cognition run` collides semantically with unwired `chorais/cli/cognition_commands.py` "cognition run <file>" (different semantics, same name) |
| 5 | `cluster` | Cluster contract loader | Real `ClusterDefinition.load_from_dict` (`cognition/cluster/model.py:27-59`) | **real** | `cognition.engine.contracts` | Stale skeleton docstring `:20`; `PersonaModel/ClusterModel` also defined in `engine/__init__.py:23-39` and `engine/contracts.py:20-52` — three model sources |
| 6 | `consensus` | Persona output aggregation | Real weighted ranking, veto at dissent>0.66, rationale block (`cognition/consensus/engine.py:31-100`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:27`; `ConsensusEngine` also stubbed in `engine/__init__.py:345` |
| 7 | `contracts` | CEG 1.0 Contract Evolution Guards | Real versioning, diff, compatibility, evolution guard, runtime integration with EE-1.0 logs (5 modules, all bodies implemented) | **real** | `cognition.engine.exceptions` | CEIT-2.5.8 scoped; operates on contract JSON, nothing wires it to live contract files — orphaned enforcement |
| 8 | `crc` | CRC-1.0 assembly / wrapping / EE wrap | Real deterministic assembly (`cognition/crc/crc_assembler.py:13`), real envelope wrap w/ sha256 trace hash (`cognition/crc/execution_wrapper.py:23-40`), EE-1.0 wrap generates `uuid4` replay ids (`cognition/crc/replay_envelope.py:17-40`) | **real** | stdlib | EE wrapper's uuid4 replay-id is non-deterministic vs CEDC determinism charter; pipeline 1.1→1.9 never invoked end-to-end by runtime |
| 9 | `debugger` | Cognition trace → chorais debugger bridge | Real event conversion, `RuntimeDebuggerSessionV1` load (`cognition/debugger/bridge.py:48`), full debug CLI (`cognition/debugger/cli.py:121`) | **real** | `chorais.runtime.runtime_debugger_v1`, `chorais.runtime.runtime_classes`, `cognition.trace.model` | Only live bridge from cognition into chorais runtime objects besides registry |
| 10 | `e2e_envelope` | ECE 1.0 End-to-End Cognition Envelope | Real builder/serializer/validator/schema/runtime-integration (`cognition/e2e_envelope/ece_builder.py:11`, `ece_runtime_integration.py:122`) | **real (orphaned)** | self-contained (`cognition.e2e_envelope.*` only) | Not imported by any chorais/chord runtime module (repo-wide grep); third envelope grammar (ECE vs EE vs NATOS) |
| 11 | `engine` | CCE core engine | **Dual reality:** `engine/__init__.py` is a self-declared stub contract — "The implementations are stubs – methods simply raise NotImplementedError" (`cognition/engine/__init__.py:7-8`), 34 raise sites L240-513; while `engine/contracts.py` (models), `engine/exceptions.py:14-165` (full hierarchy), `engine/runtime.py:36-163` (facade) and `engine/orchestrator.py:35-417` (12-stage wiring, real bodies despite stale stub docstring `:52-54`) are implemented | **partial** (spec core + real facade over real subsystems) | `cognition.behaviour/consensus/cluster/epistemic_ops/governance/hooks/io/memory/metadata/persona/trace/weights` | Biggest fragmentation: two `CognitionEngineRuntime` (`engine/__init__.py:455` stub vs `engine/runtime.py:36` real), two `PersonaModel` (`engine/__init__.py:23` vs `engine/contracts.py:20`), duplicated subsystem classes |
| 12 | `epistemic_ops` | Epistemic scoring / truth maintenance | Real scoring, uncertainty propagation, truth maintenance (`cognition/epistemic_ops/engine.py:30,72,112`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:26` |
| 13 | `fault_injection` | FIM 1.0 fault-injection matrix | Real 8 fault vectors, engine, matrix, classifier, EE-1.0 runtime integration (5 modules) | **real** | self; no `chorais` imports | Deep-cognition subsystem; no wiring from chorais runtime |
| 14 | `final_verification` | FVC 1.0 final verification/certification | Real 14×14 verification matrix, engine, bundle, EE-1.0 runtime (`cognition/final_verification/fvc_verification_engine.py:53`, `fvc_runtime_integration.py:147`) | **real** | self | Same orphan pattern |
| 15 | `governance` | Governance authority arbiter | Real rights enforcement + policy application (`cognition/governance/arbiter.py:28,53,75-129`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:24`; overlaps chorais governance CLI/`governance/` top-level domain |
| 16 | `hooks` | Hook orchestration runtime | Real stage-hook runner (`before_reasoning`, `after`, `before_cluster`, `after`) (`cognition/hooks/runtime.py:30-161`) | **real** | `cognition.engine.contracts/exceptions` | Stale skeleton docstring `:26` |
| 17 | `invariants` | SIT 1.0 semantic invariant tests | Real base classes + 7 domain invariant families + EE-1.0 runtime integration (9 modules) | **real** | self + `cognition.engine.exceptions` | Orphaned from chorais runtime |
| 18 | `invocation` | CEIT-1.5 provider invocation | Real payload construction + validation; actual invoke delegates to injected `adapter` callable — placeholder ("In a real implementation, this would be the actual provider logic") | **partial** | stdlib | Overlaps `adapter/` and `provider/`; `cognition/invocation/provider_invoker.py:91-99` |
| 19 | `io` | IO constraint validation | Real schema/multiplicity/type validation (`cognition/io/validator.py:36-193`) | **real** | `cognition.engine.contracts` | Stale skeleton docstring `:32` |
| 20 | `memory` | MESC 1.0 memory scoping/compliance/visibility | Real: extended item schema, extraction scoping, visibility enforcer, compliance tags (GDPR/CCPA/HIPAA), runtime integration + real `EphemeralMemoryManager` scope allocation | **real** | `cognition.engine.*` | `EphemeralMemoryManager` also stubbed in `engine/__init__.py:392`; tooling has its own `MemoryItem` (`cognition/tooling/tool_result_memory.py:21`) vs `memory_item_schema.py:62` — two memory item schemas |
| 21 | `metadata` | Metadata propagation | Real propagation/aggregation (`cognition/metadata/engine.py:30,65`); **shadow naive stub** in `cognition/metadata/__init__.py:4-13` (dict-merge, imported instead by anyone doing `from cognition.metadata import MetadataPropagationEngine`) | **real** (+shadow stub) | `cognition.engine.contracts` | __init__ shadow silently overrides richer engine on naive import — unification target |
| 22 | `normalisation` | CEIT-1.7 provider response normalisation | Skeleton only: docstring admits "skeleton contains only TODO markers; no logic is implemented yet" (`cognition/normalisation/provider_normaliser.py:24`), TODOs `:188-230`, returns `{}` `:231` | **stubbed** | stdlib | Blocks the CEIT-1.x pipeline (1.5→1.7→1.8) from ever producing real CRC; tests exist (`test_provider_normaliser.py`) — certify the stub |
| 23 | `persona` | CPC persona model + CEPS 1.0 cross-envelope state | Real loader (`model.py:27`) + 5 CEPS modules: state manager/mutation/snapshot/conflict/audit — atomic mutations, rollback, conflict detection, audit trails | **real** | `cognition.engine.contracts` | Stale skeleton docstring in `model.py:20`; chorais runtime has its own persona engine (PersonaBundleLoader/PersonaExecutor per CIET-2.10 locks) — parallel persona state systems |
| 24 | `pipeline_invariants` | PWI 1.0 pipeline-wide invariants + PWIV 1.0 violation envelope | Real engine/graph/runtime; abstract checker methods raise by design (`cognition/pipeline_invariants/pipeline_invariant_engine.py:82,86`), default checker real `:89` | **real** | self | Orphaned from runtime |
| 25 | `prompt_builder` | Persona/cluster prompt construction | Real canonical prompt builders (`cognition/prompt_builder/persona.py:31-100`, `cluster.py:22-80`) | **real** | `cognition.engine.contracts` | `PersonaPromptBuilder` also stubbed in `engine/__init__.py:417` |
| 26 | `provider` | LLM clients + PEC 1.0 error contract | Real stdlib-HTTP clients for openai/azure/gemini/claude/ollama/vllm (e.g. `cognition/provider/openai.py:20-40`) + real PEC error envelope/classifier/mapping/retry/drift modules; `local.py` is an intentional offline echo stub default (`cognition/provider/local.py:17-19`, `COGNITION_LOCAL_OFFLINE` default 1) | **real** (local = designed offline stub) | `cognition.provider.base/render` | Provider clients exist in cognition while chorais runtime has separate provider layer — two provider stacks (U7) |
| 27 | `provider_certification` | MPDC 1.0 multi-provider determinism certification | Real replay loops, drift analysis, 4×4 matrix, profiles, EE-1.0 runtime (5 modules) | **real** | self | Orphaned |
| 28 | `query` | QNC 1.0 query normalization | Real normalizer (NFC, null-byte rejection), SHA-256 hashing, parameter constraints, validator, EE-1.0 runtime (5 modules) | **real** | self | Two "Placeholder" metric fields in runtime integration (`cognition/query/query_runtime_integration.py:236,238`) |
| 29 | `registry` | Persona/cluster reference resolution + chord IR adapter | Real reference parsing, stdlib/hub/path resolution (`cognition/registry/resolve.py:44-317`), real chord IR compilation (`chord_adapter.py:136-183`) | **real** | `chord.stdlib.loader`, `chord.ir.*`, `chord.pipeline_v2.lowering`, `chord.parser.ast`, `chorais.scena.*`, `chorais.core_identity` | Imports private helpers consumed by `chord/cli_helpers/persona_resolver.py:15-20` — fragile private-API coupling |
| 30 | `renderer` | CEIT-1.1/1.2 CIC → provider prompt renderers | Real deterministic JSON/text rendering (despite "scaffolding" docstrings) (`cognition/renderer/json_renderer.py:10-71`, `text_renderer.py:10-60`) | **real** | stdlib | Consumes CIC 1.0 dict that no runtime path produces |
| 31 | `replay` | RDBC 1.0 replay determinism boundaries | Real classifier, drift detectors (latency/token/safety/memory/tool), RDE envelope, validator, EE-1.0 runtime (5 modules) | **real** | self | Overlaps `stress_tests/dst_drift_analyzer.py` and `runtime_orchestration/ode_drift_quantifier.py` drift semantics |
| 32 | `router` | CEIT-1.4 provider capability router | Real deterministic filtering + ranking (cost/latency/name) — TODO docstring stale (`cognition/router/provider_router.py:28-51` TODOs vs `:52-145` implementation) | **real** | stdlib | Operates on "Provider Registry v2" dict that nothing populates in runtime |
| 33 | `runtime_orchestration` | ROL/MES/DRE/EMM/OVC/OVC2/ODE/ELE 1.0 runtime orchestration | 44 real modules (~8.7k lines): schedulers, routing graphs/rules, mode models/enforcers, verification engines, failure handlers, EE-1.0 logging (`cognition/runtime_orchestration/rol_orchestrator.py:214` etc.) | **real** | self + `cognition.engine.exceptions` in some | Largest subsystem; zero imports from chorais/chord → fully orphaned; OVC vs OVC2 parallel verification stacks |
| 34 | `signals` | Signal contracts + dispatcher | Real but minimal: `SignalDispatcher.dispatch` validates and stores last signal only (`cognition/signals/__init__.py:36-47`); `SignalBus` stub separate in `engine/__init__.py:407` | **real (minimal)** | `cognition.engine.exceptions` | Two signal surfaces (`SignalDispatcher` vs `SignalBus`) |
| 35 | `simulation` | Cluster simulation & persona scoring | Real CLI (`cognition/simulation/cli.py:89`), simulator, evaluator, metrics, batch scoring | **real** | `cognition.engine.*`, stdlib | Shares `_build_context`/`_adapt_persona` boilerplate with `tools/` and `ui/` — copy-paste drift |
| 36 | `stress_tests` | DST 1.0 deterministic stress suite | Real cycle runner, drift analyzer, classifier, 12×12 scenario matrix, EE-1.0 runtime | **real** | self | Overlaps `replay/drift` and `runtime_orchestration/ode_drift_quantifier` |
| 37 | `tooling` | CTC-R 1.0 tool result contract | Real classifier, envelope, memory extraction, replay semantics, safety escalation (5 modules, dated 2026-07-13) | **real** | self | Duplicates safety-lattice (`tool_result_safety`) vs `safety-lattice-contract.md` semantics; own `MemoryItem` schema |
| 38 | `tools` | Dev tooling: benchmark, persona dashboard, trace viewer | Real CLIs driving `CognitionEngineRuntime` + renderer (`cognition/tools/benchmark.py:124`, `debug_personas.py:108`, `trace_viewer.py:76`) | **real** | `cognition.engine/runtime`, `cognition.trace` | Depend on engine facade whose subsystems are real; benchmark wraps runtime stage methods directly |
| 39 | `trace` | Deterministic trace engine + model | Real hash-chained event recording + canonical finalize (`cognition/trace/engine.py:27-138`), real `Trace/TraceModel` (`model.py:8-95`) | **real** | `cognition.engine.contracts` (TYPE_CHECKING) | `Trace` model duplicated in `engine/__init__.py:111` stub; chorais runtime has separate `RuntimeTraceEvent` |
| 40 | `ui` | Persona/cluster/trace TUI viewers | Real CLI + viewers + TUI helpers; uses `chord.cli_helpers.output_system` (`cognition/ui/cli.py:8-11`) | **real** | `chord.cli_helpers.output_system`, `cognition.ui.*` | Entry via `python -m cognition.ui` only; no console-script |
| 41 | `validator` | CEIT-1.3 CRC schema validator | Real CRC 1.0 validation (`cognition/validator/crc_validator.py:9-67`) | **real** | stdlib | "scaffolding" docstring stale |
| 42 | `verification` | Full-suite verification runner | Real pytest-subprocess suite runner + trace hash collection + tranche session log (`cognition/verification/runner.py:45-130`, `session_log.py:13`) | **real** | stdlib, subprocess | Runs `tests/cognition/**` patterns; depends on repo layout |
| 43 | `weights` | Weight composition | Real persona/cluster weight composition, averaging, effective-weight application (`cognition/weights/engine.py:32-153`) | **real** | `cognition.engine.contracts` | Stale skeleton docstring `:28` |

**Package-root file:** `cognition/execution_integration.py` — REAL, fully implemented
5-stage semantic pipeline + 6 CLI-command handlers + global registry
(`cognition/execution_integration.py:59-296,470-514`). Shallow heuristics
(substring-based semantic tags `:166-170`, fixed scores `:234-236`) — functional
but not a "cognition engine".
**Package `__init__`:** `cognition/__init__.py:1` = comment only; most subpackage
`__init__.py` are 0-1 lines (no re-exports) — internal imports go via deep paths,
which is why the `metadata/__init__.py` shadow stub silently wins for short imports.

**Count summary:** real 37 · partial 3 (`adapter`, `invocation`, `engine`) ·
stubbed 1 (`normalisation`) · mocked-stubbed 0 · spec-only 0 · empty-shell 0
(of 43).

### 2.6 Mocked / Stubbed / Missing Register

| Artefact | Evidence | Impact on M.3 |
|---|---|---|
| `chorais/cli/cognition_integration.py` — all 5 handlers mocked | `:243-250` placeholder result; `:290-299` fake steps; `:327-341` hardcoded registry; `:376-386` fake trace; `:413-419` replay always complete/hash-match | Any M.3 CLI unification must delete or re-implement before exposing `chorais cognition` |
| `setup_cognition_commands` / `setup_cognition_standalone_commands` / `execute_cognition_command` never registered | grep: only self-definitions; `chorais/cli/main.py` 0 hits | Route wiring is an M.3 work item; else commands don't exist |
| No `cognition` console script | `chorais/pyproject.toml:22-27` | Standalone cognition CLI reachable only via `python -m` |
| `cognition/normalisation/provider_normaliser.py` returns `{}` | `:24` skeleton docstring; `:188-230` TODOs; `:231` return | CEIT-1.x chain cannot produce real normalised responses; blocks CRC assembly pipeline realism |
| `cognition/adapter/provider_adapter.py` placeholder invoke | `:95-100` | No real provider invocation through adapter layer |
| `cognition/invocation/provider_invoker.py` placeholder invoke | `:91-99` | Same for invocation layer |
| `cognition/engine/__init__.py` full stub contract | `:7-8` + 34 NotImplementedError sites (L240-513) | Dead parallel API; must be reconciled/deleted in M.2 |
| `CognitionSemanticPipeline` shallow heuristics | `execution_integration.py:166-170` substring tags; `:234-236` fixed scores | "Cognition run" outputs are heuristic, not inference; rename or deepen |
| `local` provider offline echo default | `provider/local.py:17-19` (env default 1) | Default `cognition run --provider` path returns truncated echo, not model output |
| `query_runtime_integration.py` placeholder metrics | `:236,238` "Placeholder" fields | QNC runtime logs carry placeholder metrics |
| `intake.md` / `verify.md` placeholders | 2-line files; referenced by `test_fastlane_compliance.py:13-25` | CEIT-1.11 fastlane flow is vacuous — prompts are placeholders |
| `tests/results/CEIT/2.9.25/` empty (`.gitkeep` only) | dir listing | CEIT-2.9.25 results never materialized (U3-adjacent; ratification R-6) |
| Missing: main.py cognition wiring; console script; e2e runtime test; CEIT-2.8.x code location | §2.4, §2.8 | Each is a concrete M.1+ verification/wiring task |
| EE-1.0 replay wrapper emits `uuid4` replay ids | `cognition/crc/replay_envelope.py:36-37` | Violates CEDC determinism charter expectations for replay lineage |
| NATOS v2 hardcodes `deterministic: True` | `chorais/natos/natos_envelope_v2.py:196` | Envelope metadata asserts determinism regardless of execution reality — M.3 correctness item |

### 2.7 Duplication & Fragmentation Risks

| Risk | Evidence | Unify in |
|---|---|---|
| **Two CognitionEngineRuntime classes** — stub (`engine/__init__.py:455`, execute raises) vs facade (`engine/runtime.py:36`, wired) | `cognition/engine/__init__.py:455-513` vs `engine/runtime.py:36-163` | M.2 |
| **Two persona/cluster model sets** — `engine/__init__.py:22-39` vs `engine/contracts.py:19-52` (+ loaders `persona/model.py`, `cluster/model.py`) | same | M.2 |
| **Duplicated subsystem stubs in `engine/__init__.py`** — ConsensusEngine `:345`, GovernanceAuthorityArbiter `:328`, MetadataPropagationEngine `:355`, HookOrchestrationRuntime `:364`, EphemeralMemoryManager `:392`, WeightCompositionEngine `:296`, PersonaPromptBuilder `:417`, DeterministicTraceEngine `:440`, SignalBus `:407` — each shadowing the real implementations in `consensus/`, `governance/`, `metadata/`, `hooks/`, `memory/`, `weights/`, `prompt_builder/`, `trace/` | list verified | M.2 |
| **Third MetadataPropagationEngine** — naive dict-merge stub in `metadata/__init__.py:4-13` shadows `metadata/engine.py:19` for short imports | verified | M.2 |
| **Two "cognition run" semantics** — engine CLI (`cognition/cli/main.py:100`, query+provider) vs file CLI (`chorais/cli/cognition_commands.py:28`, file pipeline); plus mocked integration variant (`cognition_integration.py:229`) | verified | M.3 |
| **Envelope grammar zoo** — NATOS v1 (`chorais/natos/natos_envelope.py:24-79`, 8 kinds incl. OUTPUT_*/CALL_*/MESSAGE_*), NATOS v2 (`natos_envelope_v2.py:32-42`, 9 types), cognition EE-1.0 (`execution-envelope-contract.md`), cognition ECE 1.0 (`e2e_envelope/*`), cognition RDE 1.0 (`replay/replay_envelope.py:187`), PWIV 1.0 violation envelope (`pipeline_invariants/pipeline_violation_envelope.py:239`) | verified | M.3 |
| **`execution_integration.py` mirrors chorais commands** — handlers named trace/profile/replay/determinism/lineage/distributed while real chorais commands of the same names (`chorais/cli/main.py:397-490`) are envelope-based and cognition-free | verified | M.3 |
| **Provider stack duplication** — cognition `provider/` HTTP clients + `router/provider_router.py` vs chorais runtime provider/routing layers | cognition side verified; chorais-side itemization UNKNOWN (U7) | M.3 |
| **Docstring drift** — at least 14 modules carry "All method bodies must raise NotImplementedError()" skeleton docstrings while bodies are real (behaviour `:26`, weights `:28`, consensus `:27`, memory/manager `:23`, metadata `:26`, hooks `:26`, governance `:24`, epistemic_ops `:26`, persona/model `:20`, cluster/model `:20`, io `:32`, prompt_builder/persona `:27`, trace `:23`, engine/orchestrator `:54`) | grep-verified | M.2 doc pass (ratification R-3) |
| **Two persona state systems** — cognition CEPS 1.0 (`persona/persona_state_*.py`, 5 modules) vs chorais runtime persona engine locked in CIET-2.10.1.1 | CIET-2.10 recon `:8-12` | M.3 |
| **Two verification stacks** — OVC 1.0 (4 modules) vs OVC 2.0 (6 modules) in `runtime_orchestration/` | file listing | M.2 |
| **Shadow analysis** — `cognition/analysis/placeholder_gap_detector.py:8` scans for placeholders but findings are not surfaced anywhere (U6) | — | M.2 |

### 2.8 `tests/cognition/` coverage map

130 test files total (`find tests/cognition -name "test_*.py" | wc -l` → 130).

| Area | Files | What they exercise | Gap vs contracts |
|---|---|---|---|
| `runtime_orchestration/` (45) | test_{rol_*, mes_*, dre_*, emm_*, ovc_*, ovc2_*, ode_*, ele_*} | 1:1 unit coverage of ROL/MES/DRE/EMM/OVC/OVC2/ODE/ELE modules — matches ledger tranches 2.6.0-2.6.5, 2.6.V2 | No cross-layer orchestration test (OVC engine unit-tested, not run end-to-end) |
| `contracts/` (5) | CEG 1.0 modules | version/diff/compat/guard/runtime-integration | No test binds CEG to actual contract files under docs/ |
| `e2e_envelope/` (5) | ECE builder/schema/serializer/validator/runtime | ECE 1.0 in isolation | ECE never exercised with real CEIT-2.5.x subsystem outputs |
| `fault_injection/` (5) | FIM vectors/engine/matrix/classifier/runtime | unit logic | No injection into a live pipeline |
| `final_verification/` (5) | FVC matrix/engine/bundle/runtime | unit logic | Certification runs on synthetic data only |
| `invariants/` (9) | SIT 1.0: 7 domains + base + runtime | invariant checks | Invariants not wired to any executor outside their own module |
| `pipeline_invariants/` (4) | PWI engine/graph/runtime/violation envelope | unit logic | Abstract checker raise paths (`pipeline_invariant_engine.py:82,86`) covered only via Default checker |
| `provider_certification/` (5), `stress_tests/` (5) | MPDC / DST | unit logic | No real-provider replay loops |
| Root-level (~30) | e.g. `test_contract_compliance_x11x.py` (749 lines: CIC/CEC/CRC/CMC/CPC/CSC/CTC/EE/CEDC schema compliance), `test_determinism_regression.py` (536 lines), `test_persona_state_*.py` (5 CEPS suites), `test_query_*`, `test_replay_*`, `test_tool_result_*`, `test_provider_error_*`, `test_e2e_pipeline.py`, `test_fastlane_compliance.py`, `test_crc_assembler.py`, `test_crc_validator.py`, `test_json_renderer.py`, `test_text_renderer.py`, `test_execution_wrapper.py`, `test_placeholder_gap_detector.py`, `test_provider_adapter.py`, `test_provider_invoker.py`, `test_provider_router.py`, `test_provider_normaliser.py` | CEIT-1.x + CEPS + PEC + QNC + CTC-R | gaps below |

**Explicit gaps:**
- `test_e2e_pipeline.py:4-6` self-declares "minimal scaffolding; they do not enforce contract logic" — the only "pipeline e2e" test is explicitly not e2e.
- **No test executes `CognitionEngineRuntime.execute` end-to-end** (engine facade + orchestrator + subsystems) — largest single gap (`engine/runtime.py:77`).
- **No test covers `chorais/cli/cognition_commands.py` or `cognition_integration.py` handlers** (dead code has zero direct tests; none found by grep).
- **No test covers `cognition/cli/main.py` run flow** (the only wired cognition CLI).
- `test_provider_normaliser.py` tests a module that returns `{}` (`normalisation/provider_normaliser.py:231`) — tests certify a stub.
- CEIT-2.7/2.8 cognition-adjacent code has no tests/cognition presence (U3).
- `tests/cognition/__pycache__` shows 84 cached test files vs 30 root-level sources — stale caches of renamed/moved tests (hygiene note only).

## 3. M.0.B — Grammar Drift Analysis (EBNF ↔ ANTLR4)

### 3.1 Methodology & provenance verification

**Artefacts compared:** `chorais/spec/chord.ebnf` (736 lines, 219 `::=` rules; last
line carries no trailing newline) against `chorais/chord/grammar/Chord.g4` (1,208
lines: 194 parser rules + 123 lexer tokens/fragments).

**Method:** rule-by-rule walk. Every EBNF rule was located in the G4 (name match,
alternative-count match, alternative-order match, member-set match, optionality/
repetition match). Then the reverse walk: every G4 parser rule and every G4 lexer
token not present in the EBNF was catalogued. Drift classes: **benign**
(cosmetic/naming), **structural** (different shape/alternatives), **semantic**
(same shape, different meaning/precedence), **breaking** (one accepts what the
other rejects; subdivided *exercised* vs *latent* per fixture evidence).

**Provenance verification:** `Chord.g4:4` embeds `spec_sha256: 794f8265…` —
recomputed hash of the current `spec/chord.ebnf` matches exactly, so the shipped G4
is *generated from* the current EBNF text (no hash staleness). The hash proves
provenance of the source text, **not** structural equivalence — that gap is what
this analysis fills. The shipped G4 is byte-identical to the inline `grammar_text`
template in `scripts/generate_chord_g4_from_spec.py` (verified in memory,
hash-substituted). The runtime parser is ANTLR-generated
(`chord/parser/ast.py:16-17` imports `generated.ChordLexer`/`ChordParser`), so G4
drift rows are *behavioral* in production, not theoretical.

**Script inventory:** all eight parser/grammar scripts read in full (§3.2).
**Supporting evidence:** tests inventory (§3.5-adjacent fixtures), NATOS sources
(§3.6), Batch-K/L session logs (§3.7), commit archaeology.

### 3.2 Tooling capability map (parser-regeneration tooling)

| Tool | Capability | Gap / verdict |
|---|---|---|
| `scripts/reconcile_grammar.py --check` | Two-direction **keyword/token surface** check between inline `grammar_text` and EBNF; hard gate on word-keyword drift (reconcile_grammar.py:9-26, 105-124) | **No structural check** — rule shape, alternative order, colon optionality, member subsets, precedence are invisible to it. Current run: **PASS** with 1 informational escape literal (`\\`, reconcile_grammar.py:42) |
| `scripts/rebuild_chord_parser.sh` | Backup → reconcile (hard gate, `:62-63`) → regenerate G4 + AST model (`:71-72`) → ANTLR (`:83`) → artifact-hygiene (`:83-95`) → `chord-sanity tests --summary` (`:106`) | Sanity = parse-only round-trip over `tests/`; does not diff EBNF semantics vs G4 semantics |
| `scripts/generate_chord_g4_from_spec.py` (1,247 lines) | **The** EBNF→G4 emitter. Embeds the entire G4 as a static raw-string template (`grammar_text`, line 30) and substitutes only `__SPEC_HASH__` (line 1240) before writing `chord/grammar/Chord.g4` (`:1242`) | **Static — the authoritative emitter.** `reconcile_grammar.py:4-6` declares its inline `grammar_text` the authoritative G4 source; `rebuild_chord_parser.sh:8,71` invokes it. Shipped `Chord.g4` == its template (verified) |
| `scripts/generate_chord_g4_from_spec_dynamic.py` (353 lines) | Dynamic converter: parses EBNF rules at runtime (`:59-138`), mechanically converts (`:141-204`), writes `Chord.g4` (`:343`) | **NO — dead emitter.** Output would *clobber* the shipped G4 with a materially different grammar: no keyword-token lexer section (`lexer_rules = {}`, line 262), `IGNOREWS` renaming (`:256-257`), different IDENTIFIER (`[a-zA-Z]`-leading, `:335`), different NUMBER_LITERAL (`:337`). Not referenced by `rebuild_chord_parser.sh`. **Clobber hazard — retire in M.1** |
| `scripts/ebnf_to_g4.py` (309 lines) | Older naive converter; docstring *claims* "authoritative" (`:4`) but output does not resemble the shipped G4 | **NO — stale/aspirational; superseded. Clobber hazard — retire in M.1** |
| `scripts/reconcile_grammar.py --extract/--extract-ebnf` | Dump G4 literals / EBNF keywords for manual diffing | Manual eyeball only |
| `scripts/generate_ast_model_from_spec.py` (358 lines) | EBNF → deterministic AST node schema; emits `ast_model_v2.json` + `ast_model_v2.py` (`:349-350`) | Authoritative for AST-model artefacts only; **not** for the G4. EOF-safe flush at line 84 (handles the unterminated final rule — see OverrideEntry note §3.3.7) |
| `scripts/generate_chord_g4_from_spec.py.backup` | Stale backup of the static generator | NO — informational only; retire/guard in M.1 |
| `scripts/rebuild_chord_parser.sh` (111 lines) | Full parser-stack rebuild pipeline | **What it rebuilds:** `chord/grammar/Chord.g4`, `chord/parser/generated/ast_model_v2.{json,py}`, ANTLR Python bindings in `chord/parser/generated/` |

**Divergence verdict:** the two *generation* scripts (`generate_chord_g4_from_spec.py`
vs `generate_chord_g4_from_spec_dynamic.py`) **diverge materially**. The shipped G4
matches the **static** one exactly; the dynamic one would produce a different grammar
(different lexer, different rule naming, no keyword tokens, `IGNOREWS`). Both
`ebnf_to_g4.py` and `generate_chord_g4_from_spec_dynamic.py` are dead emitters that
would clobber the frozen G4 if invoked — retire or guard in M.1 (reconciliation step 2).

### 3.3 Template C — Grammar Drift Table (EBNF ↔ ANTLR4)

Drift types: `benign` / `structural` / `semantic` / `breaking` (suffix
`[exercised]` = a current fixture/test exercises the divergence; `[latent]` = no
current fixture exercises it). "≡" means shape- and alternative-identical.

#### 3.3.0 File-level / lexical layer

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ChordFile | `ChordFile ::= _ { TopLevelDecl _ }` (spec/chord.ebnf:1) | `chordFile : (topLevelDecl)* EOF` (Chord.g4:13-15) | benign | `_` ≡ WS skip | none |
| TopLevelDecl | 11 alternatives (spec/chord.ebnf:3-13) | 11 alternatives, same order (Chord.g4:17-29) | benign | order matters not for disjoint anchors | none |
| Identifier | `Letter { Letter \| Digit \| "_" \| "-" }` — must start with a letter (spec/chord.ebnf:17-19) | `IDENTIFIER : [a-zA-Z_] [a-zA-Z0-9_-]*` — allows leading `_` (Chord.g4:1184) | **breaking [latent]** | G4 accepts `_foo`, EBNF rejects; no fixture relies on it | pick one (recommend EBNF-strict) and note in spec |
| Name / NameWithVersion | `Name ::= Identifier`; `NameWithVersion ::= Name "@" Version` (spec/chord.ebnf:21-23) | `name : IDENTIFIER`; `nameWithVersion : name AT version` (Chord.g4:1060-1066) | benign | identical shape | none |
| Version | `Digit { Digit \| "." Digit } \| "latest"` (spec/chord.ebnf:22) | `NUMBER_LITERAL (DOT NUMBER_LITERAL)* \| 'latest'` (Chord.g4:1072-1074) | **breaking [latent]** | via NUMBER_LITERAL, G4 accepts `foo@-1`, `foo@1e3` (negative/exponent versions); EBNF rejects. EBNF `1.2.3` ≡ G4 `1.2.3` ✓ | constrain G4 version to unsigned int chain, or ratify G4-wider |
| ReservedKeyword | 61 word keywords (spec/chord.ebnf:25-46) | all 61 present as lexer tokens (Chord.g4:1082-1183; true/false/null → BOOLEAN_LITERAL/NULL_LITERAL 1182-1183) | benign (for the 61) | full keyword table in §3.5 | none |
| — G4-only reserved words | *(no EBNF counterpart)* | ~41 additional word tokens (Chord.g4:1087-1180): `extends, expansion, safety, composition, general, custom, entry_stage, outputs, inputs, graph, nodes, overrides, as, description, strategy, barrier, deterministic, all` + 20 field-name tokens (`reasoning_modality` … `io_multiplicity`, `weights`, `signals`, `hooks`, `metadata_requirements`, `metadata_propagation`) | **breaking [latent]** | G4 lexes these as keywords → they cannot be IDENTIFIER anywhere; EBNF `Identifier` (line 17) accepts all of them. E.g. `assemblies: { safety X@1.0 }` (Chord.g4:377-379 requires IDENTIFIER) fails in G4, parses per EBNF. Full table §3.5 | M.1 decision: either add these to EBNF ReservedKeyword (ratify G4 reservation) or soften G4 (contextual keywords). K-gate caveat: touching persona field tokens is a frozen-surface change |
| ReferencePart | `Identifier \| ReservedKeyword` (spec/chord.ebnf:48-49) | **no rule** — folded into `mapKey` (Chord.g4:961-1042) | **breaking [exercised]** | EBNF allows all 61 reserved words as reference segments/map keys; G4 `mapKey` excludes ≥17 of them (`with, timeout, parallel, wait, aggregate, continue, partial, freeze, inheritance, visibility, imports, capabilities, override` + `true/false/null` as BOOLEAN/NULL). Root cause of the L-Q9(c)/L.6 `timeout` collisions (Batch-L log:1181-1183) | M.1: widen `mapKey` to the full EBNF ReferencePart set or narrow EBNF — see §3.9 step 4 |
| Reference | `ReferencePart { "." ReferencePart }` (spec/chord.ebnf:50) | `mapKey (DOT mapKey)*` (Chord.g4:1068-1070) | **breaking [latent]** | same-shape, member subset: `config.timeout` parses per EBNF, fails in G4 | same as ReferencePart row |
| StringLiteral / StringChar | `'"' StringChar* '"'`; StringChar described in comment (spec/chord.ebnf:52-53) | `STRING_LITERAL : '"' (~["\n\\] \| '\\' .)* '"'` (Chord.g4:1201) | benign | escape semantics live in a comment on the EBNF side; G4 `\`-escape any-char. reconcile_grammar.py whitelists the `\\` literal (reconcile_grammar.py:42) | none |
| NumberLiteral (Sign/Integer/Float/Exponent) | `[Sign] (IntegerLiteral \| FloatLiteral)`; Sign `+/-`; Float requires fraction digits; exponent only on floats (spec/chord.ebnf:55-59) | `NUMBER_LITERAL : '-'? INT ('.' INT)? ([eE] [+-]? INT)?` (Chord.g4:1202) | **breaking [latent]** | G4 **rejects** `+5` (no `+` sign); G4 **accepts** `5e3` (int-exponent) which EBNF rejects; EBNF float `5.0` ≡ G4. Both directions diverge | align: add `+` to G4 or drop Sign from EBNF; decide exponent policy |
| BooleanLiteral / NullLiteral | `"true" \| "false"`; `"null"` (spec/chord.ebnf:61-62) | `BOOLEAN_LITERAL : 'true' \| 'false'`; `NULL_LITERAL : 'null'` (Chord.g4:1182-1183) | benign | | none |
| Comment | `//`-line, `#`-line, `/*…*/` block (spec/chord.ebnf:64-66) | `LINE_COMMENT : ('//' \| '#') ~[\r\n]* -> skip`; `BLOCK_COMMENT : '/*' .*? '*/' -> skip` (Chord.g4:1206-1207) | semantic (edge) | EBNF line-comment consumes the trailing Newline; G4 doesn't (harmless). Block comment: EBNF `{ANY_CHAR}` reads greedy-to-last-`*/` by convention; G4 `.*?` stops at **first** `*/` — differs for sources containing `*/` inside the comment | document EBNF non-greedy intent; no parser change needed |
| Whitespace / `_` | `Whitespace ::= " "…; _ ::= { Whitespace \| Comment }` (spec/chord.ebnf:68-69) | `WS : [ \t\r\n]+ -> skip` (Chord.g4:1205); `_` dropped by design (ebnf_to_g4.py:230-244) | benign | equivalent | none |
| — G4-only unused tokens | *(none)* | `LT : '<'` (Chord.g4:1187); `SEMICOLON : ';'` (1189) | benign | defined, never referenced by parser rules | optional cleanup in M.1 |

#### 3.3.1 Values

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| Value | `PrimitiveValue \| List \| Map \| ReferenceValue \| StringValue` (spec/chord.ebnf:73-77) | `value : primitiveValue \| valueList \| mapValue \| referenceValue \| stringValue` (Chord.g4:913-919) | benign | identical order; ANTLR ordered-choice resolves the shared `STRING_LITERAL` prefix of primitiveValue/stringValue the same way EBNF ordering intends | none |
| PrimitiveValue | String/Number/Boolean/Null (spec/chord.ebnf:79-82) | (Chord.g4:921-926) | benign | | none |
| ReferenceValue | `Reference` (spec/chord.ebnf:84) | `referenceValue : reference` (Chord.g4:928-930) | benign | member-subset issue tracked at Reference row | — |
| StringValue | `StringLiteral \| InterpolatedString \| Heredoc` (spec/chord.ebnf:86-88) | `stringValue : STRING_LITERAL \| heredoc` (Chord.g4:932-935) | **structural** | G4 drops the `InterpolatedString` alternative; `${…}`/`{{…}}` are absorbed **lexically** into STRING_LITERAL/HEREDOC and post-parsed by the AST builder (evidence: `tests/unit/test_ast.py:289-296` expects structured interpolation nodes from a heredoc) | M.1: decide whether interpolation is lexical (current G4 reality) or structural (current EBNF text); align both; wire or delete the orphan rules (next row) |
| InterpolatedString / Interpolation / FormatSpec | `'"' { StringChar \| Interpolation } '"'`; `"${" _ Reference _ [":" FormatSpec] "}" \| "{{" _ Reference _ "}}"` (spec/chord.ebnf:90-95) | `interpolatedString : STRING_LITERAL` (937-939); `interpolationContent : STRING_LITERAL` (941-943); `interpolation : IDENTIFIER COLON IDENTIFIER` (945-947); `formatSpec : IDENTIFIER` (949-951) | **structural + dead code** | All four G4 rules are **orphaned** (unreachable from `chordFile`; verified by grep — zero references). G4 `interpolation` accepts `foo:bar` — nothing like EBNF's `${ Reference : FormatSpec }` / `{{ Reference }}` | delete the orphans or implement them; M.1 must pick the lexical-interpolation story first |
| List | `"[" _ [ Value { _ "," _ Value } ] _ "]"` (spec/chord.ebnf:97) | `valueList : LBRACKET (value (COMMA value)*)? RBRACKET` (Chord.g4:953-955) | benign | comma mandatory in both | none |
| Map | `"{" _ [ MapEntry { _ ["," _] MapEntry } ] _ "}"` (spec/chord.ebnf:99) | `mapValue : LBRACE (mapEntry (COMMA? mapEntry)*)? RBRACE` (Chord.g4:957-959) | benign | optional separator commas both sides | none |
| MapEntry | 5 alternatives, keys are `Identifier`; alts 1-3 colon optional: `Identifier [":" ] Value`; `Identifier {"." Identifier} [":"] Value`; `Identifier Reference [":"] Value`; `Identifier "->" Identifier`; `Identifier Identifier "->" Identifier` (spec/chord.ebnf:100-104) | `mapEntry : mapKey (COLON)? value \| mapKey (DOT mapKey)+ (COLON)? value \| mapKey reference (COLON)? value \| mapKey ARROW mapKey \| mapKey mapKey ARROW mapKey` (Chord.g4:1044-1050) | **breaking [exercised]** | alt1/4/5 shapes ≡ but key set: EBNF `Identifier` vs G4 `mapKey` (superset incl. keyword tokens — G4 accepts `routing { routing: x }`, EBNF doesn't; G4 **rejects** `args { timeout: 30 }`, EBNF accepts). alt2: EBNF zero-or-more dots vs G4 one-or-more (benign — subsumed by alt1). alt3: `Reference` vs `reference` — subset drift. L.6/L-Q9(c) root cause | §3.9 step 4 |
| Heredoc | `Heredoc ::= HeredocHeader Newline HeredocBody HeredocTerminator`; `TerminatorId ::= UpperLetter { UpperLetter \| Digit \| "_" }` — 1+ chars, `A-Z` first (spec/chord.ebnf:108-120) | single lexer token `HEREDOC : '<<' [A-Z_][A-Z0-9_]+ '\r'? '\n' (.\|'\r'\|'\n')*? '\r'? '\n' [ \t]* [A-Z_][A-Z0-9_]+` (Chord.g4:1208; parser rule `heredoc : HEREDOC` 1054-1056) | **breaking [latent]** | (a) G4 requires **2+** tag chars; EBNF allows 1 (`<<A`…`A` valid per EBNF, invalid in G4). (b) G4 allows `_`-leading tags; EBNF doesn't. (c) G4 allows `[ \t]*` indent before the terminator and no trailing newline — G4-wider. (d) EBNF `RawPrefix ::= "RAW:"` (spec/chord.ebnf:111) is an **EBNF-internal orphan** (HeredocHeader never references it) and has no G4 counterpart. Diagnostic coverage: `tests/chord/syntax/test_parser_diagnostics_xm2.py:136-143` pins the malformed-lowercase-tag case (both grammars reject) | define tag grammar once (2+ char, `[A-Z_]` first?) and mirror; decide RAW support |
| RawPrefix / Tag | `RawPrefix ::= "RAW:"`; `Tag ::= Identifier` (spec/chord.ebnf:111-112) | absent | **structural (EBNF-side orphan)** | Tag is effectively folded into the HEREDOC token | fold into §3.9 step 5 heredoc work |

#### 3.3.2 Persona surface — Batch K frozen baseline (M-R1/C-Q3 protected)

Per Batch-K freeze: `HITL-3-BATCH-K-SESSION-LOG.md:2173-2184` ("Persona grammar
gate: Batch K modifications complete and round-trip validated; the gate remains
CLOSED"). M-R1 reopens it only as a frozen baseline; C-Q3 permits mutation only
where reconciliation requires it.

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| PersonaCognitionDecl / Body / FieldList | spec/chord.ebnf:124-131 | Chord.g4:33-43 | benign ≡ | frozen ✓ | none (any change = K-gate sign-off) |
| personaCognitionField — 26 alternatives | spec/chord.ebnf:133-159 (Description, Profile, ReasoningModality, CognitivePriorities, WeightingPreferences, Temperament, SignatureHierarchy, Composability, Weights, InheritanceRules, GovernanceBoundaries, InteractionRights, EpistemicOperations, ConsensusBehaviour, AggregationModes, QuantitativeCapabilities, TransformationRules, AuthorityModel, BehaviourModes, Signals, Hooks, Memory, MetadataRequirements, MetadataPropagation, IoSchema, IoMultiplicity) | Chord.g4:45-72 — same 26, same order | **benign ≡ (frozen ✓)** | exact match confirmed per the K baseline | none — any edit needs user sign-off (K Addendum, K log:283-285) |
| DescriptionField | `"description" _ ":" _ StringValue` (spec/chord.ebnf:161) | `DESCRIPTION COLON stringValue` (Chord.g4:74-76) | benign | StringValue ≡ stringValue modulo the interpolation question (§3.3.1) | none |
| ProfileField / ReasoningModalityField / ProfilePostureField | colon + StringLiteral (spec/chord.ebnf:163, 176-177, 648-649) | `PROFILE COLON STRING_LITERAL` (79-80); `REASONING_MODALITY COLON STRING_LITERAL` (114-116); `POSTURE COLON STRING_LITERAL` (760-762) | benign ≡ | | none |
| UseProfileField | `"use" _ "profile" _ StringLiteral` (spec/chord.ebnf:165) | `USE PROFILE STRING_LITERAL` (Chord.g4:82-84) | benign ≡ | | none |
| CognitivePrioritiesField / SignatureHierarchyField | colon + List (spec/chord.ebnf:179-188) | `COGNITIVE_PRIORITIES COLON valueList` (119-120); `SIGNATURE_HIERARCHY COLON valueList` (130-132) | benign ≡ | | none |
| **IdentityField** | `"identity" _ [":" _] **Map**` (spec/chord.ebnf:167) | `identityField : IDENTITY (COLON)? **value**` (Chord.g4:86-88) | **breaking [latent] — inside the frozen persona surface** | G4 accepts `identity: foo` / `identity: [1,2]` (any value); EBNF requires a Map. All sibling fields use mapValue ≡ Map. This is the **one intra-persona divergence** found in the rule-by-rule K-baseline check | M.1 decision + user sign-off: align EBNF to G4 (`Map`→`Value`) or G4 to EBNF (ratification R-1). Do NOT touch outside M.1's ratified step |
| Governance/Behavioral/Lifecycle/Forensics/Ethics/Compatibility/WeightingPreferences/Temperament/Composability/Weights/InheritanceRules/GovernanceBoundaries/InteractionRights/EpistemicOperations/ConsensusBehaviour/AggregationModes/QuantitativeCapabilities/TransformationRules/AuthorityModel/BehaviourModes/Signals/Hooks/Memory/MetadataRequirements/MetadataPropagation/IoSchema/IoMultiplicity/Metadata fields | `[":" _] Map` or `":" List` per field (spec/chord.ebnf:168-243) | `(COLON)? mapValue` / `COLON valueList` per field (Chord.g4:90-212) | benign ≡ | colon-optional convention matches throughout | none |
| PersonaConfigDecl / Body / FieldList / Field — 12 alternatives | spec/chord.ebnf:246-267 (Profile, UseProfile, Identity, Governance, Compatibility, IoMultiplicity, MetadataRequirements, MetadataPropagation, IoSchema, Hooks, Signals, Memory) | Chord.g4:216-241 — same 12, same order | **benign ≡ (frozen ✓)** | contains the IdentityField divergence above via shared rule | see IdentityField row |
| MetadataField placement | defined between persona cognition and persona config (spec/chord.ebnf:241-243); used by Assembly/Profile/Posture field lists | `metadataField` (Chord.g4:194-196); NOT in personaCognitionField/personaConfigField | benign ≡ | metadata is deliberately persona-excluded in both | none |
| PersonaDecl / Body / Section — 8 sections | `cognition, config, inheritance, visibility, imports, uses, overrides, capabilities` in that order (spec/chord.ebnf:271-285) | Chord.g4:245-262 — same 8, same order | **benign ≡ (frozen ✓)** | the unified persona grammar is EBNF≡G4 exact | none |
| PersonaInheritanceBody | `{ { "extends" _ NameWithVersion _ } }` (spec/chord.ebnf:287-288) | `(EXTENDS nameWithVersion)*` (Chord.g4:264-266) | benign ≡ | | none |
| PersonaVisibilityBody | `{ Identifier StringLiteral }` — exactly one pair (spec/chord.ebnf:290-291) | `LBRACE IDENTIFIER STRING_LITERAL RBRACE` (Chord.g4:268-270) | benign ≡ | note: `visibility` body name position rejects G4-only reserved words (covered by §3.5 class) | — |
| PersonaImportsBody | `{ { "persona" NameWithVersion } }` (spec/chord.ebnf:293-294) | `(PERSONA nameWithVersion)*` (272-274) | benign ≡ | | none |
| PersonaUsesBody | `{ { ("cognition" \| "config") NameWithVersion } }` (spec/chord.ebnf:296-297) | `(COGNITION nameWithVersion \| CONFIG nameWithVersion)*` (276-278) | benign ≡ | | none |
| PersonaOverridesBody | `{ { "override" NameWithVersion Map } }` (spec/chord.ebnf:299-300) | `(OVERRIDE nameWithVersion mapValue)*` (280-282) | benign ≡ | | none |
| PersonaCapabilitiesBody | `"{" { "requires" StringLiteral } "}"` (spec/chord.ebnf:302-303) | `LBRACE (REQUIRES STRING_LITERAL)* RBRACE` (Chord.g4:284-286) | **benign ≡ — see fragment note below** | **this is the fragment the directive calls `Cluster ::= "{ " { "requires" StringLiteral } " }"`** | none |

**Fragment note (directive item).** No rule named `Cluster ::= "{" { "requires"
StringLiteral } "}"` exists in the current EBNF (full read) nor anywhere in its git
history (`git log --all -S 'Cluster ::=' -- spec/chord.ebnf` → empty). The
structurally identical fragment in the live grammar is `PersonaCapabilitiesBody`
(spec/chord.ebnf:302-303) with G4 counterpart `personaCapabilitiesBody`
(Chord.g4:284-286) — **EBNF ≡ G4 exactly** (zero-or-more `requires` + StringLiteral,
no comma separators). Cluster bodies (`clusterCognitionBody`/`clusterConfigBody`)
are Map-based, not requires-lists, in both grammars (Chord.g4:298-304). Verdict:
**no drift on the named fragment**; if the directive intended a chorus-graph cluster
requirements fragment, it is UNKNOWN/absent from all artefacts and is raised as
ratification item R-5 (errata E5).

#### 3.3.3 Cluster surface (absorbed per M-R2; C-Q2 definition applied)

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ClusterCognitionDecl / ClusterConfigDecl | `"cluster" ">" ("cognition"\|"config") NameWithVersion Body` (spec/chord.ebnf:307-311) | `CLUSTER GT (COGNITION\|CONFIG) nameWithVersion body` (Chord.g4:290-296) | benign ≡ | | none |
| ClusterCognitionBody / ClusterConfigBody / ClusterFieldList | both bodies use the same ClusterFieldList (spec/chord.ebnf:313-319) | `clusterCognitionBody`/`clusterConfigBody` both → `clusterFieldList` (Chord.g4:298-308) | benign ≡ | | none |
| ClusterField — 30 alternatives | spec/chord.ebnf:321-350 | Chord.g4:310-341 — same 30, same order | benign ≡ | shares IdentityField divergence (via identityField) | see IdentityField row |
| — cluster `requires` fragment | *absent* | *absent* | benign | see fragment note above | none |

**C-Q2 note:** per C-Q2, "cluster grammar" also includes the chorus-graph fragment
and any cluster-related envelope grammar. The chorus graph edge/directive rows are
in §3.3.7 (`GraphEdge`, `GraphDirective`); the envelope-grammar finding (no NATOS
grammar surface exists) is §3.6.

#### 3.3.4 Chorus surface

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ChorusDecl / Body / Section — 11 alternatives | spec/chord.ebnf:356-370 | Chord.g4:347-367 — same 11, same order | benign ≡ | | none |
| ChorusAssembliesBlock / List / Entry | `"assemblies" [":"] { Identifier NameWithVersion }` (spec/chord.ebnf:372-379) | `ASSEMBLIES (COLON)? chorusAssembliesList` / `IDENTIFIER nameWithVersion` (Chord.g4:369-379) | benign ≡ | entry name position rejects G4-only reserved words (§3.5) | — |
| ChorusRouting/Providers/Memory/Safety/Execution/Metadata/Governance/Compatibility blocks | `"<kw>" _ [":" _] Map` (spec/chord.ebnf:381-408) | `ROUTING (COLON)? mapValue` etc. (Chord.g4:381-419) | benign ≡ | 8 blocks, all match; `safety` is a G4-only reserved word (§3.5) | — |
| ChorusUsesField / ChorusUseProfileField | spec/chord.ebnf:396-399 | Chord.g4:401-407 | benign ≡ | | none |

#### 3.3.5 Scena surface (incl. stages, transitions, G.3 qualifiers)

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ScenaDecl | `"scena" ">" NameWithVersion ["extends" NameWithVersion] Body` (spec/chord.ebnf:412) | `SCENA GT nameWithVersion (EXTENDS nameWithVersion)? scenaBody` (Chord.g4:423-425) | benign ≡ | | none |
| ScenaBody / ScenaSection — 15 alternatives | spec/chord.ebnf:414-430 | Chord.g4:427-447 — same 15, same order | benign ≡ | | none |
| ScenaStageDecl | `"stage" Identifier [":" TypeAnchor] [Governance] [Qualifier] Body` (spec/chord.ebnf:432) | `STAGE IDENTIFIER (COLON scenaTypeAnchor)? scenaStageGovernance? scenaStageQualifier? scenaStageBody` (Chord.g4:449-451) | benign ≡ | | none |
| ScenaTypeAnchor — 5 alternatives | `tool \| persona \| cluster \| memory \| custom` (spec/chord.ebnf:434) | `TOOL \| PERSONA \| CLUSTER \| MEMORY \| CUSTOM` (Chord.g4:453-459) | benign ≡ (reservations differ — `custom` is a G4-only reserved word, §3.5) | | — |
| ScenaStageGovernance | `"@" Identifier "(" Identifier ")"` (spec/chord.ebnf:436-437) | `AT IDENTIFIER LPAREN IDENTIFIER RPAREN` (Chord.g4:461-463) | benign ≡ | | none |
| ScenaStageQualifier — 5 alternatives | parallel \| wait \| aggregate \| barrier \| deterministic (spec/chord.ebnf:439-444) | same 5, same order (Chord.g4:465-471) | benign ≡ | | none |
| ScenaParallelQualifier | `">" "parallel" (TimeoutClause)? (StrategyQualifier)?` (spec/chord.ebnf:446-447) | `GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?` (Chord.g4:473-475) | benign ≡ | | none |
| TimeoutClause / TimeoutMode / Duration / TimeUnit | `"timeout" _ Duration _ TimeoutMode`; `Digit+ TimeUnit`; `ms\|s\|m\|h`; `continue\|partial\|freeze` (spec/chord.ebnf:449-455) | `TIMEOUT DURATION_LITERAL timeoutMode` (Chord.g4:477-479); `DURATION_LITERAL : INT ('ms'\|'s'\|'m'\|'h')` (1203) | benign ≡ | Digit+ ≡ INT; lexer longest-match gives `30s` → DURATION_LITERAL over NUMBER_LITERAL | none |
| ScenaStrategy/Barrier/Deterministic/Wait/Aggregate qualifiers | spec/chord.ebnf:457-470 | Chord.g4:487-505 | benign ≡ | `strategy`, `barrier`, `deterministic` are G4-only reserved words (§3.5) | — |
| ScenaStageBody / ScenaStageItem — 4 alternatives | invocation \| transition \| with \| as (spec/chord.ebnf:472-477) | Chord.g4:507-516 — same 4, same order | benign ≡ | | none |
| ScenaAsBlock / AsBody / WithBlock / WithBody | spec/chord.ebnf:479-485 | Chord.g4:518-532 | benign ≡ | `as`, `all` are G4-only reserved words (§3.5) | — |
| ScenaInvocationStmt / Args | `[TypeAnchor] Identifier [Args]`; `"(" [Arg {"," Arg}] ")"` (spec/chord.ebnf:487-491) | `(scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs?`; `LPAREN (arg (COMMA arg)*)? RPAREN` (Chord.g4:534-540) | benign ≡ | | none |
| ScenaInvocationArg | `ReferencePart ":" Value \| Value` (spec/chord.ebnf:493-495) | `mapKey COLON value \| value` (Chord.g4:542-545) | **breaking [exercised]** | kwarg keys: EBNF allows all 61 reserved words; G4 mapKey excludes `timeout` etc. This is the exact root cause recorded in Batch-L: `default_timeout` fixture revert `ChordParseError: no viable alternative near 'timeout'`… `timeout` is absent from the grammar's allowed kwarg-identifier token list (Batch-L log:1181-1183) | §3.9 step 4 |
| ScenaTransitionStmt | `goto \| when Value -> \| on_error` (spec/chord.ebnf:497-500) | `GOTO IDENTIFIER \| WHEN value ARROW IDENTIFIER \| ON_ERROR IDENTIFIER` (Chord.g4:547-551) | benign ≡ | | none |
| ScenaResourcesBlock / Category / CategoryName / Entry | ReferencePart-keyed (spec/chord.ebnf:502-512) | mapKey-keyed (Chord.g4:553-567) | **breaking [latent]** | ReferencePart→mapKey member-subset class (dotted keys fine in both; reserved-word keys differ) | §3.9 step 4 |
| ScenaProvidersBlock / Entry | `ReferencePart ":" **Map**` (spec/chord.ebnf:514-518) | `mapKey COLON **value**` (Chord.g4:569-575) | **breaking [latent]** | G4 accepts `providers: foo` / `providers: [a]` / `providers: ref` after the key; EBNF requires a Map | narrow G4 to mapValue or widen EBNF |
| ScenaMemory / Safety blocks + entries | `ReferencePart ":" Map` (spec/chord.ebnf:520-526) | `mapKey COLON mapValue` (Chord.g4:577-591) | benign ≡ (subset class on keys) | | — |
| ScenaIngressBlock / Entry / Field | spec/chord.ebnf:528-535 | Chord.g4:593-603 | benign ≡ (subset class on keys) | | — |
| ScenaAllow / Deny / ArtifactPattern / PatternValue | `StringLiteral \| List` (spec/chord.ebnf:537-546) | `STRING_LITERAL \| valueList` (Chord.g4:605-620) | benign ≡ | | none |
| ScenaRegistryBlock / Entry | spec/chord.ebnf:548-552 | Chord.g4:622-628 | benign ≡ (subset class on keys) | `registry` reserved in EBNF (line 34) ≡ G4 REGISTRY token | — |
| ScenaRunBlock | `"run" "{" "chorus" ":" NameWithVersion "}"` (spec/chord.ebnf:554) | `RUN LBRACE CHORUS COLON nameWithVersion RBRACE` (Chord.g4:630-632) | benign ≡ | | none |
| ScenaEntryStageField | `"entry_stage" ":" Identifier` (spec/chord.ebnf:556-557) | `ENTRY_STAGE COLON IDENTIFIER` (Chord.g4:634-636) | benign ≡ | `entry_stage` is a G4-only reserved word (lexer ENTRY_STAGE 1110; not in EBNF ReservedKeyword) — §3.5 | — |
| ScenaUsesField / Metadata / Governance / Compatibility | spec/chord.ebnf:559-568 | Chord.g4:638-652 | benign ≡ | | none |

#### 3.3.6 Expansion surface

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ExpansionDecl | `"expansion" _ ">" _ ExpansionCategory _ NameWithVersion _ ExpansionBody` (spec/chord.ebnf:572) | `EXPANSION GT expansionCategory nameWithVersion expansionBody` (Chord.g4:656-658) | benign ≡ | `expansion` is a G4-only reserved word (EXPANSION, Chord.g4:1088) | — |
| ExpansionCategory — 9 alternatives | providers\|memory\|safety\|cognition\|persona\|cluster\|assembly\|composition\|general (spec/chord.ebnf:574-582) | same 9, same order (Chord.g4:660-670) | benign ≡ | `safety`, `composition`, `general` are G4-only reserved words (§3.5) | — |
| ExpansionBody / FieldList / Field | spec/chord.ebnf:584-590 | Chord.g4:672-683 | benign ≡ | | none |
| ExpansionMapField | `ExpansionMapField ::= MapEntry` (spec/chord.ebnf:592-593) | `expansionMapField : mapEntry` (Chord.g4:685-687) | benign ≡ (inherits MapEntry class) | key-set drift (§3.3.1 MapEntry row) propagates here — counted once at §3.3.1, not re-counted | §3.9 step 4 |
| ExpansionUsesField | `"uses" _ [":" _] ExpansionUsesBlock` (spec/chord.ebnf:595-596) | `USES (COLON)? expansionUsesBlock` (Chord.g4:689-691) | benign ≡ | | none |
| ExpansionUsesBlock / ExpansionUseEntry | `{ ExpansionCategory NameWithVersion ["as" Identifier] }` (spec/chord.ebnf:598-602) | `expansionUseEntry : expansionCategory nameWithVersion (AS IDENTIFIER)?` (Chord.g4:693-699) | benign ≡ | `as` is a G4-only reserved word (AS, Chord.g4:1130) and **not** in EBNF ReservedKeyword — alias spelled `as` parses per EBNF, fails in G4 (§3.5 class) | — |

#### 3.3.7 Assembly / Graph / Node surface (incl. shared field rules)

Shared field rules (used by assembly, profile, posture, node surfaces; already cited
at §3.3.2 persona rows): `DescriptionField` (spec/chord.ebnf:161 ≡ Chord.g4:74-76),
`ProfileField` (163 ≡ 77-79), `UseProfileField` (165 ≡ 82-84), `IdentityField`
(167 ≡ 86-88 — **the frozen-surface Map→value divergence, counted once at §3.3.2**),
`GovernanceField` (168 ≡ 90-92), `BehavioralField` (169 ≡ 94-96), `LifecycleField`
(170 ≡ 98-100), `ForensicsField` (171 ≡ 102-104), `EthicsField` (172 ≡ 106-108),
`CompatibilityField` (173-174 ≡ 110-112), `SignalsField` (spec/chord.ebnf:225 ≡
Chord.g4:182-184), `HooksField` (227 ≡ 186-188), `MemoryField` (229 ≡ 190-192),
`MetadataField` (242-243 ≡ 194-196). All ≡ except IdentityField.

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| AssemblyDecl | `"assembly" NameWithVersion ["extends" NameWithVersion] Body` (spec/chord.ebnf:606) | `ASSEMBLY nameWithVersion (EXTENDS nameWithVersion)? assemblyBody` (Chord.g4:703-705) | benign ≡ | `extends` is G4-only reserved (EXTENDS, 1087) | — |
| AssemblyField — 16 alternatives | spec/chord.ebnf:613-628 | Chord.g4:715-732 — same 16, same order | benign ≡ | shared rules per the preamble above | — |
| AssemblyInputsField | `"inputs" _ Map` — **no colon production** (spec/chord.ebnf:677-678) | `INPUTS COLON mapValue` — **colon mandatory** (Chord.g4:802-804) | **breaking [latent]** | G4 rejects `inputs {…}` (EBNF-legal); EBNF rejects `inputs: {…}` (G4-required). Fixture scan found no colon-less usage → latent | §3.9 step 5 (colon policy) |
| AssemblyOutputsField | `("output" \| "outputs") _ Map` — no colon (spec/chord.ebnf:680-681) | `(OUTPUT \| OUTPUTS) COLON mapValue` (Chord.g4:806-808) | **breaking [latent]** | same class as inputs row | §3.9 step 5 |
| AssemblyUsesField / UsesBlock / UsesEntry | `"uses" _ [":" _] UsesBlock`; `("persona"\|"cluster") NameWithVersion "as" Identifier` (spec/chord.ebnf:683-688) | `USES (COLON)? usesBlock`; `(PERSONA\|CLUSTER) nameWithVersion AS IDENTIFIER` (Chord.g4:810-820) | benign ≡ | `as` reservation note (§3.5) | — |
| AssemblyGraphField / GraphBlock | `"graph" _ GraphBlock`; block = `{ { (NodeDecl \| GraphEdge \| GraphDirective) _ } }` (spec/chord.ebnf:690-693) | `GRAPH (COLON)? graphBlock`; `LBRACE (nodeDecl \| graphEdge \| graphDirective)* RBRACE` (Chord.g4:822-828) | benign (G4-wider colon) | EBNF has no colon; G4 makes it optional — accepts a superset | — |
| GraphEdge | `ReferencePart "->" ReferencePart` (spec/chord.ebnf:694) | `(mapKey \| nameWithVersion) ARROW (mapKey \| nameWithVersion)` (Chord.g4:830-832) | **breaking [latent]** | two drifts: G4 **adds** `name@version` edges (EBNF-wider); G4 **narrows** endpoints to mapKey (loses the 16 reserved words, §3.5). EBNF rejects `Main@1.0 -> Sub`; G4 rejects `timeout -> retry` | §3.9 steps 4/6 |
| GraphDirective | `ReferencePart _ [Reference _] Map` (spec/chord.ebnf:695) | `mapKey reference? mapValue` (Chord.g4:834-836) | **breaking [latent]** | key narrowed ReferencePart→mapKey (subset class); value widened Map→mapValue (G4-wider) | §3.9 step 4 |
| AssemblyNodesField / NodesBlock / NodeDecl | spec/chord.ebnf:697-702 | Chord.g4:838-848 — benign G4-wider colon on `nodes`; NodeDecl ≡ exact (`NODE IDENTIFIER USING (nameWithVersion \| IDENTIFIER) nodeBody`, 846-848) | benign ≡ | | none |
| NodeField — 9 alternatives | args\|routing\|providers\|models\|execution\|memory\|GenericBlock\|Hooks\|Signals (spec/chord.ebnf:708-716) | same 9, same order (Chord.g4:858-868) | benign ≡ | | — |
| GenericBlockField | `ReferencePart _ Map` (spec/chord.ebnf:718-719) | `mapKey mapValue` (Chord.g4:870-872) | **breaking [latent]** | same dual drift as GraphDirective: key subset + value wider | §3.9 step 4 |
| NodeArgsField / NodeRoutingField / NodeProvidersField | `"args"\|"routing"\|"providers" _ Map` — no colon (spec/chord.ebnf:721-724) | `ARGS (COLON)? mapValue` etc. (Chord.g4:874-884) | benign (G4-wider colon) | | — |
| NodeModelsField / NodeExecutionField / NodeMemoryField | `"models"\|"execution"\|"memory" _ Map` — no colon (spec/chord.ebnf:725-728) | `MODELS COLON mapValue` / `EXECUTION COLON mapValue` / `MEMORY COLON mapValue` (Chord.g4:886-896) | **breaking [latent]** (×3, one row per construct; counted as 3) | G4 requires colon; EBNF has no colon production. No fixture uses colon-less node fields (verified: `analyst.chord:193` and `assembly_full_test.chord:22` `memory{` are persona-/assembly-level optional-colon rules, not node-level) | §3.9 step 5 |
| AssemblyOverridesField / OverridesBlock | `"overrides" _ OverridesBlock` (spec/chord.ebnf:730-733) | `OVERRIDES (COLON)? overridesBlock` (Chord.g4:898-904) | benign (G4-wider colon) | | — |
| OverrideEntry | alt1 `NameWithVersion _ Map`; alt2 `("persona"\|"cluster") Identifier _ Map` (spec/chord.ebnf:735-736; file ends without trailing newline) | `nameWithVersion COLON mapValue \| (PERSONA \| CLUSTER) IDENTIFIER mapValue` (Chord.g4:906-909) | **breaking [exercised]** (alt1) / benign ≡ (alt2) | alt1: G4 **requires** colon, EBNF has none — and the shipped fixture uses the colon form: `overrides { Writer@1.2: { … } }` (tests/unit/test_ast.py:320). EBNF is out of sync with the tested G4 reality. alt2 ≡ exact | §3.9 step 5 (add `[":"]` to EBNF alt1) |

#### 3.3.8 Profile / Posture surface

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ProfileDecl / Body / FieldList | spec/chord.ebnf:632-636 | Chord.g4:736-746 | benign ≡ | | none |
| ProfileFieldDecl — 9 alternatives | ProfilePosture, Identity, Governance, Behavioral, Lifecycle, Forensics, Ethics, Compatibility, Metadata (spec/chord.ebnf:638-646) | same 9, same order (Chord.g4:748-758) | benign ≡ | shares IdentityField divergence (§3.3.2) | see IdentityField row |
| ProfilePostureField | `"posture" _ ":" _ StringLiteral` (spec/chord.ebnf:648-649) | `POSTURE COLON STRING_LITERAL` (Chord.g4:760-762) | benign ≡ | colon required in both | none |
| PostureDecl / Body / FieldList | spec/chord.ebnf:653-657 | Chord.g4:766-776 | benign ≡ | | none |
| PostureFieldDecl — 5 alternatives | requires, forbids, defaults, compatibility, metadata (spec/chord.ebnf:659-663) | same 5, same order (Chord.g4:778-784) | benign ≡ | | — |
| PostureRequires/Forbids/Defaults/Compatibility fields | `"kw" _ [":" _] Map` — colon optional, Map (spec/chord.ebnf:665-675) | `REQUIRES (COLON)? mapValue` etc. (Chord.g4:786-800) | benign ≡ | colon convention ≡ (`[":"]` ↔ `(COLON)?`); `mapValue` ≡ `Map` shape (Chord.g4:957-959) so no width drift here | none |
| — posture `defaults` + Batch-H hook | `"defaults" _ [":" _] Map` (spec/chord.ebnf:671-672) | `DEFAULTS (COLON)? mapValue` (Chord.g4:794-796); DEFAULTS token (1144) | benign ≡ | H.2 DefaultsRegistry consumes this at IR level, not grammar level — see §3.7 | none |

### 3.4 Precedence mismatch analysis

**3.4.0 No operator grammar exists.** Neither grammar defines arithmetic,
comparison, logical, or pipe (`|`) operator layers — there is no expression-
precedence ladder to reconcile. The only operator-like tokens in either grammar are
`ARROW` (`->`, map edges), `AT` (`@`, name@version binding), `COLON`, `DOT`,
`COMMA` (spec/chord.ebnf:100-104; Chord.g4:1044-1050, 1188-1193). Pipe filters (`|`)
do not exist in either grammar. **UNKNOWN → confirmed absent**: a grep of both
artefacts found no operator tokens beyond the structural ones above.
Precedence-relevant surface therefore reduces to (a) alternative ordering in
recursive rules, (b) lexer longest-match/keyword priority, (c) heredoc termination,
(d) interpolation absorption.

| # | Construct | EBNF order | G4 order | Verdict |
|---|---|---|---|---|
| 1 | `Value` alternatives | Primitive \| List \| Map \| Reference \| String (spec/chord.ebnf:73-77) | primitive \| list \| map \| reference \| string (Chord.g4:913-919) | ≡ identical; ordered-choice resolves the shared `STRING_LITERAL` prefix of Primitive/String identically. No mismatch |
| 2 | `mapEntry` alternatives | 5 alts, key-prefix ordering (spec/chord.ebnf:100-104) | 5 alts, same order (Chord.g4:1044-1050) | **prefix ambiguity, resolved identically**: alt1 (`key [:] value`) is a prefix of alts 2/3/5. ANTLR ALL(*) and EBNF ordered-choice both pick the first viable alternative — e.g. `a.b: v` → alt2 (alt1's `value` cannot start with `.`), `a b -> c` → alt5. **Any regeneration must preserve alternative order** (semantic drift risk, not a current mismatch) |
| 3 | ScenaStageItem | invocation \| transition \| with \| as (spec/chord.ebnf:472-477) | same (Chord.g4:507-516) | ≡; first tokens disjoint (TypeAnchor/Identifier vs GOTO/WHEN/ON_ERROR vs WITH vs AS) |
| 4 | graphBlock members | nodeDecl \| graphEdge \| graphDirective (spec/chord.ebnf:693) | same order (Chord.g4:826-828) | ≡; `a -> b` selects graphEdge (directive needs a value-start token after the key), `a {…}` selects graphDirective; `NODE` anchor selects nodeDecl. Ordered-choice equivalent in both |
| 5 | Keyword-vs-identifier lexing | ReservedKeyword is a *sibling* of Identifier; nothing forbids reserved spellings from matching Identifier (spec/chord.ebnf:17, 25-46) — EBNF-as-written is ambiguous there | keyword tokens (Chord.g4:1082-1180) all precede `IDENTIFIER` (1184) → keyword wins by declared-first priority at equal length | **structural difference in how reservation is enforced** — see §3.5. EBNF reserves by rule context; G4 reserves globally at the lexer |
| 6 | `DURATION_LITERAL` vs `NUMBER_LITERAL` | `Duration ::= Digit+ TimeUnit`; `ms\|s\|m\|h` (spec/chord.ebnf:452-453) | `DURATION_LITERAL : INT ('ms'\|'s'\|'m'\|'h')` after NUMBER_LITERAL (Chord.g4:1202-1203) | ≡ via longest-match: `30s` → DURATION (3 chars beats 2); bare `30` → NUMBER. `timeout 30s continue` fixtures (tests/test_g5_timeout_semantics.py:74-119) confirm behavior |
| 7 | `entry_stage` vs `stage`; `outputs` vs `output` | both are contextual literals in EBNF (spec/chord.ebnf:556-557, 681); **neither `entry_stage` nor `outputs` is EBNF-reserved**, so they are legal Identifiers elsewhere | `ENTRY_STAGE` (1110) precedes `STAGE` (1111); `OUTPUTS` (1118) precedes `OUTPUT` (1117) — longest match wins, plus both become globally reserved | benign for the declared positions; part of the G4-only reservation class (§3.5) |
| 8 | Heredoc terminator | first body line equal to TerminatorId alone ends the body (spec/chord.ebnf:116-120) | `HEREDOC` uses lazy `.*?` up to the **first** `'\n' [ \t]* TAG` (Chord.g4:1208) | ≡ semantics (first terminator wins). Tag-shape drift itself is §3.3.1 |
| 9 | Interpolation `${…}` / `{{…}}` | structurally inside `InterpolatedString` (spec/chord.ebnf:90-95) | lexically absorbed into `STRING_LITERAL`/`HEREDOC` (Chord.g4:1201, 1208); orphan rules 937-951 unreachable | **semantic**: EBNF text promises grammar-level interpolation; G4 delivers opaque strings post-processed by the AST builder (evidence: tests/unit/test_ast.py:289-296). Where runtime interpolation is applied outside the parser: **UNKNOWN** (out of grammar scope; flagged for M.0.C — see §4.2 InterpolationIR) |
| 10 | name@version binding | `Name "@" Version`; Version = digit-chain \| latest (spec/chord.ebnf:21-23) | `name AT version`; `version : NUMBER_LITERAL (DOT NUMBER_LITERAL)* \| 'latest'` (Chord.g4:1060-1074) | ≡ ordering (`@` binds the full dotted version chain, incl. `1.2.3` both sides). Width drift only via NUMBER_LITERAL sign/exponent (§3.3.0 Version row). Note: `latest` is an implicit G4 token via the parser literal (1073) — likely reserved in G4 name positions; EBNF allows `latest` as an Identifier. Behavioral priority of implicit literals not verifiable without running ANTLR — flagged UNKNOWN U1 in §6 |

**Colon-policy classes (summary).** EBNF uses three conventions — colon required
(`DescriptionField`, ebnf:161; `ProfilePostureField`, 648-649), colon optional
(`IdentityField` family, 167-174; posture fields, 665-675; `uses`, 596/683-684),
**no colon production** (assembly `inputs`/`output(s)` 677-681; node
`args`/`routing`/`providers`/`models`/`execution`/`memory` 721-728; `OverrideEntry`
alt1 735). G4 normalizes to `(COLON)?` for most (874-884, 898-900, 822-824, 838-840)
but hard-requires `COLON` for exactly the fields where EBNF has no colon at all
(802-808, 886-896) plus `overrideEntry` alt1 (907). That inversion — G4 mandatory
where EBNF forbids, G4 optional where EBNF is silent — is the single largest breaking
cluster in the drift table.

### 3.5 Inline grammar fixtures & keyword collisions

#### 3.5.1 Inline grammar-fixture inventory

No test embeds EBNF (`::=`) or G4 (`grammar Chord`, `lexer grammar`, `parser
grammar`) source — verified by repo-wide grep over `chorais/tests/` (zero hits). All
inline grammar *fragments* are chord source fixtures fed to the real parser. Files
calling `parse_chord_text`: **22 test files**.

| Fixture site | Content | Relevance |
|---|---|---|
| `tests/unit/test_ast.py:57-145` | minimal chorus / scena / expansion / persona fixtures | baseline parse coverage for TopLevelDecl surfaces |
| `tests/unit/test_ast.py:183, 214` | `execution: { step_limit 30 }` + assertion | **L.6 record**: the former inline-`timeout` kwarg was renamed `step_limit` test-side (Batch-L log:1350, carried from Batch-K log:2164). Grep confirms **no `timeout` token remains anywhere in `test_ast.py`** — the directive's premise ("test_ast.py carries an inline-`timeout` grammar fixture") is **stale** |
| `tests/unit/test_ast.py:286-296` | heredoc with `${…}` interpolation inside the body | evidence that interpolation is post-lexical (AST-builder), not grammar-level (§3.3.1 StringValue row, §3.4 row 9) |
| `tests/unit/test_ast.py:318-329` (esp. :320) | `overrides { Writer@1.2: { … } }` — **colon form** | the only fixture exercising `overrideEntry` alt1; pins G4's required colon against EBNF's colon-less alt1 (§3.3.7 OverrideEntry row) |
| `tests/test_g5_timeout_semantics.py:74-119` | three scena-stage fixtures: `stage W > parallel timeout 30s continue\|partial\|freeze` | `timeout` in its **reserved position** (TimeoutClause) — legal in both grammars; these are the only inline-`timeout` fixtures in the tree; further timeout fixtures at :288-349, :359+ |
| `tests/chord/syntax/test_parser_diagnostics_xm2.py:128-133` | `scena Broken@1.0.0 {` | asserts parse error — the malformation is the missing `>` after `scena`, **not** the 3-segment version (both grammars accept `@1.0.0`) |
| `tests/chord/syntax/test_parser_diagnostics_xm2.py:135-143` | `metadata: { note: <<bad … bad }` | malformed-heredoc diagnostic: lowercase tag rejected by HEREDOC lexer shape (Chord.g4:1208) — keeps the §3.3.1 tag-drift repair honest if tags are ever loosened |
| `tests/golden/invocations/input.chord:16` | `tool call_api(url: "…", default_timeout: 30)` | **L-Q9(c) ratified ingestion golden** (canonical hash `b2aec57a…`, Batch-L log:1211, carried at 1421). `default_timeout` lexes as IDENTIFIER → valid `mapKey`. The reverted `timeout: 30` form does **not** parse (Batch-L log:1181-1184) — the golden is pinned to the mapKey-subset reality |

**Verification of Batch-L's "resolved test-side" claim:** confirmed — no fixture
uses `timeout` in a kwarg/identifier position; `timeout` survives only in its legal
reserved position (test_g5_timeout_semantics.py:74-119 et seq.). The *grammar-side*
collision remains latent in every kwarg/map-key rule (§3.3.1 MapEntry, §3.3.5
ScenaInvocationArg) — test-side resolution, not grammar-side.

#### 3.5.2 Table A — EBNF `ReservedKeyword` (61) ↔ G4 lexer tokens

All 61 are present in the G4 (✓ verified against Chord.g4:1082-1183;
`true/false/null` → BOOLEAN/NULL_LITERAL, 1182-1183). `mapKey` column = usable as
G4 map/directive/reference key (set membership from Chord.g4:961-1042).

| EBNF ln | Keywords | G4 tokens (ln) | in mapKey? |
|---|---|---|---|
| 25 | persona, cluster, assembly, chorus, scena | PERSONA 1082, CLUSTER 1083, ASSEMBLY 1084, CHORUS 1085, SCENA 1086 | ✓ all |
| 26 | stage, tool, goto, when, on_error | STAGE 1111, TOOL 1112, GOTO 1114, WHEN 1115, ON_ERROR 1116 | ✓ all |
| 27 | cognition, config | COGNITION 1089, CONFIG 1090 | ✓ all |
| 28 | node, using, args | NODE 1094, USING 1095, ARGS 1096 | ✓ all |
| 29 | assemblies | ASSEMBLIES 1097 | ✓ |
| 30 | routing, providers, models | ROUTING 1098, PROVIDERS 1099, MODELS 1100 | ✓ all |
| 31 | execution, memory, phases | EXECUTION 1101, MEMORY 1102, PHASES 1103 | ✓ all |
| 32 | resources, ingress | RESOURCES 1104, INGRESS 1105 | ✓ all |
| 33 | allow, deny | ALLOW 1106, DENY 1107 | ✓ all |
| 34 | registry, run | REGISTRY 1108, RUN 1109 | ✓ all |
| 35 | output, return | OUTPUT 1117, RETURN 1119 | ✓ all |
| 36 | true, false, null | BOOLEAN_LITERAL 1182 / NULL_LITERAL 1183 | ✗ all (lexical literals, not key-tokens) |
| 37 | metadata | METADATA 1178 | ✓ |
| 38 | profile, posture | PROFILE 1132, POSTURE 1133 | ✓ all |
| 39 | use, uses | USE 1134, USES 1121 | ✓ all |
| 40 | identity, governance, behavioral | IDENTITY 1135, GOVERNANCE 1136, BEHAVIORAL 1137 | ✓ all |
| 41 | lifecycle, forensics, ethics, compatibility | LIFECYCLE 1138, FORENSICS 1139, ETHICS 1140, COMPATIBILITY 1141 | ✓ all |
| 42 | requires, forbids, defaults | REQUIRES 1142, FORBIDS 1143, DEFAULTS 1144 | ✓ all |
| 43 | parallel, wait, aggregate, with | PARALLEL 1145, WAIT 1146, AGGREGATE 1147, WITH 1151 | ✗ all |
| 44 | timeout, continue, partial, freeze | TIMEOUT 1153, CONTINUE 1154, PARTIAL 1155, FREEZE 1156 | ✗ all |
| 45 | inheritance, visibility, imports, capabilities | INHERITANCE 1125, VISIBILITY 1126, IMPORTS 1127, CAPABILITIES 1128 | ✗ all |
| 46 | override | OVERRIDE 1129 | ✗ |

#### 3.5.3 Table B — the mapKey exclusion set (exact: 16)

These EBNF-reserved words are valid `ReferencePart` members (spec/chord.ebnf:48-49)
and valid `Identifier`-spelled map keys under EBNF-as-written, but **absent from G4
`mapKey`** (Chord.g4:961-1042): `timeout, with, parallel, wait, aggregate, continue,
partial, freeze, inheritance, visibility, imports, capabilities, override` (word
tokens exist but unused in mapKey) + `true, false, null` (lex as
BOOLEAN/NULL_LITERAL, cannot be keys). This is the collision class behind the
L.6/L-Q9(c) `timeout` failures (Batch-L log:1181-1184). *(Earlier working notes said
"≥17"; the exact token-by-token count is 16 — errata E3.)*

#### 3.5.4 Table C — G4-only reserved words (exact: 41)

All lex as keywords in G4 (cannot be `IDENTIFIER` anywhere) but are **not**
EBNF-reserved, so EBNF `Identifier` (spec/chord.ebnf:17) accepts them:

| Class | Words (G4 token ln) |
|---|---|
| Structural / positional (18) | `extends` 1087, `expansion` 1088, `safety` 1091, `composition` 1092, `general` 1093, `entry_stage` 1110, `custom` 1113, `outputs` 1118, `inputs` 1120, `graph` 1122, `nodes` 1123, `overrides` 1124, `as` 1130, `description` 1131, `strategy` 1148, `barrier` 1149, `deterministic` 1150, `all` 1152 |
| Persona/cognition field names (23) | `reasoning_modality` 1157, `cognitive_priorities` 1158, `weighting_preferences` 1159, `temperament` 1160, `signature_hierarchy` 1161, `composability` 1162, `weights` 1163, `inheritance_rules` 1164, `governance_boundaries` 1165, `interaction_rights` 1166, `epistemic_operations` 1167, `consensus_behaviour` 1168, `aggregation_modes` 1169, `quantitative_capabilities` 1170, `transformation_rules` 1171, `authority_model` 1172, `behaviour_modes` 1173, `signals` 1174, `hooks` 1175, `metadata_requirements` 1176, `metadata_propagation` 1177, `io_schema` 1179, `io_multiplicity` 1180 (METADATA 1178 is EBNF-reserved and excluded) |

**Lexer fragment/literal mismatches** (beyond §3.3.0 rows): `STRING_LITERAL` G4
`~["\n\\]` vs EBNF comment-described `StringChar` (spec/chord.ebnf:52-53) — benign
(escape policy only in an EBNF comment); `HEREDOC` tag shape — §3.3.1; G4 implicit
literal `'latest'` (Chord.g4:1073) has no EBNF reservation — see U1.

#### 3.5.5 Remaining keyword-collision risks

1. **Kwarg / map-key positions** (`mapEntry`, `ScenaInvocationArg`, `ScenaResources`,
   `ScenaIngress`, `ScenaRegistry`, `graphDirective`, `GenericBlockField`): any of
   the 16 Table-B words as a key fails in G4. `timeout` is the exercised case
   (Batch-L log:1181-1183); the other 15 are latent.
2. **Identifier/alias positions**: all 41 Table-C words fail in G4 name/alias
   positions that EBNF accepts as `Identifier` — e.g. chorus assembly aliases
   (Chord.g4:377-379), uses-entry aliases (818-820), expansion aliases (693-699),
   node names (846-848), stage names (449-451), invocation targets (534-540),
   `visibility` body name (268-270), `scenaTypeAnchor` value `custom` (453-459).
3. **`latest`** (Chord.g4:1073, implicit parser literal): likely reserved in G4
   name positions via implicit-token priority; legal `Identifier` per EBNF. The
   behavioral consequence could not be verified without running ANTLR — **UNKNOWN U1**,
   flagged for an M.1 lexer check.
4. **Currently-safe fixture identifiers** (`step_limit`, `default_timeout`, `url`,
   `note`) are unreserved — no active fixture collision remains. Any *new* fixture
   using a Table-B/C word in a name position would re-open the collision class.
5. EBNF-as-written ambiguity: `ReservedKeyword` never excludes reserved spellings
   from `Identifier` (spec/chord.ebnf:17 vs 25-46) — EBNF arguably accepts *all 61*
   reserved words as bare identifiers/keys wherever `Identifier` is the rule. G4
   accepts none of them outside `mapKey`'s whitelist. This asymmetry is the root
   formal cause of the whole breaking class (see §3.4 row 5).

### 3.6 NATOS envelope grammar fragments

**Verdict: no grammar surface, therefore no EBNF↔G4 drift possible.**

- `chorais/spec/` contains only the chord EBNF; `chorais/chord/grammar/` contains
  only `Chord.g4`. A grep of `chorais/natos/` for grammar artefacts (`.ebnf`, `.g4`,
  ANTLR imports, `spec/` references) found **zero** hits.
- Envelope shape is enforced by dataclasses/enums/JSON, not a grammar:
  `chord/natos/natos_envelope.py:1-15` (enum + dataclass definitions), `:113-120`
  (fragment/validation logic); `chord/natos/payload_routing.py:46-119`
  (size-threshold → Abyss routing decision — plain Python branch, not a grammar);
  `chord/natos/versioning_enforcement.py:28-40` (integer-constraint enforcement).
- Payload parsing/rejection is schema/dataclass-driven JSON validation, not
  tokenization: no lexer, no parser rules, no keyword surface exists to drift.
- **M-R1 names "Envelope grammar" as a Batch-M surface** (Batch-M session log §2).
  Since no envelope grammar artefact exists today, any M.1 "envelope grammar" work
  would be **new surface creation** (gated by M-R3's "new entities only when M.0
  analysis identifies a gap"), **not** reconciliation of drifted EBNF↔G4 rules.
  Raised as ratification item R-4; the design choice belongs to the M.1 charter
  discussion, not to grammar reconciliation.

### 3.7 Batch-H / post-K/L drift check

**3.7.1 Batch-H DefaultsRegistry (H.2).** Registry: `chord/defaults.py:182`
(`DefaultsRegistry`). IR hooks (production, not grammar):
`chord/pipeline/assembly_lowering.py:44` (injected_keys, H.2 record), `:92`
(defaults_applied). Grammar side: the only defaults surface is
`postureDefaultsField` (spec/chord.ebnf:671-672 ≡ Chord.g4:794-796 + `DEFAULTS`
token, 1144) — **≡ exact**. Defaults are injected at IR/lowering level; no grammar
rule, keyword, or AST-model node was added by H.2. **No H-driven grammar or IR-hook
drift.**

**3.7.2 Batch-K persona freeze (rule-by-rule re-verification).** Freeze ruling:
persona grammar gate CLOSED (`HITL-3-BATCH-K-SESSION-LOG.md:2173-2175`; Batch K
CLOSED at 2184); the `test_ast.py` inline-`timeout` item was explicitly carried to
the successor as L.5b (K log:2164). Re-verification (this pass): all persona rules
compared EBNF↔G4 with extra care — PersonaCognition (26 fields, spec/chord.ebnf:133-159
≡ Chord.g4:45-72), PersonaConfig (12 fields, ebnf:246-267 ≡ g4:216-241), PersonaDecl
8 sections (ebnf:271-285 ≡ g4:245-262), all bodies (Inheritance/Visibility/Imports/
Uses/Overrides/Capabilities, ebnf:287-303 ≡ g4:264-286). Result: **EBNF ≡ G4 exactly
across the frozen baseline, with the single exception of `identityField`** (`Map` vs
`value`, ebnf:167 vs g4:85-87 — §3.3.2 row).

**3.7.3 Batch-L rulings & post-K drift.**
- **L-Q8**: CLI LSP snapshot ratified as carried baseline (Batch-L log:1419) — not
  grammar-touching.
- **L-Q9(c)**: ingestion golden regenerated and pinned under the **frozen** grammar
  — canonical hash `b2aec57a0b6ca6e3d40c136ca2cac6a6ec94ac1de0b7a78c3c6a71e9371f4b91`
  (L log:1211, carried at 1421); xm8 manifest entries updated under standing
  ratification protocol (L log:1213-1215).
- **Timeout collisions — test-side only**: `execution: { timeout 30 }` →
  `step_limit` (L log:1350; now tests/unit/test_ast.py:183, 214); `input.chord:16`
  fixture kept at `default_timeout: 30` because `timeout: 30` does not parse
  (L log:1181-1184). Root cause documented as grammar-side (mapKey exclusion) but
  *resolved test-side* — consistent with §3.5.1.
- **x2021 fixture repair**: ratified "pure repair of impossible fixtures" (L
  log:1359-1376); pins `b58ea379…` / `f852eeb2…` (L log:1369-1370). Test-side only,
  no grammar artefact touched.
- **L closure**: 17,435 passed / 0 failed / 0 errors (L log:1396-1399); L explicitly
  recorded "grammar surfaces untouched per the Gap 4 boundary (L-R4)" and "all
  `timeout` keyword collisions resolved test-side" (L log:1423-1425).
- **M-R2 supersedes**: L's handoff note "ECOS-B owns cluster grammar unification"
  (L log:1425) and Batch-K Addendum 2 §7 are **overturned** by M-R2 — cluster
  grammar is now a Batch-M surface (Batch-M log §2). The §3.3.3 cluster table
  reflects the M-R2 reality.
- **Post-K/L grammar drift found: none.** All L changes were test-side; the only
  grammar-adjacent residue is the pre-existing mapKey collision class that L
  resolved *around*, not through (§3.5.1).

### 3.8 Drift counts & top findings

**Drift-count summary (Template C rows, §3.3.0-§3.3.8):**

| Class | Rows | Notes |
|---|---|---|
| benign | 78 | incl. all-≡ confirmations for persona (except identityField), cluster, chorus, expansion, profile/posture, most scena |
| breaking | 19 rows (**4 exercised** / 15 latent) | exercised: ReferencePart (3.3.0), MapEntry (3.3.1), ScenaInvocationArg (3.3.5), OverrideEntry (3.3.7). Rows bundle constructs: the NodeModels/Execution/Memory row = 3 fields; the G4-only-reserved row = 41 words; Table-B class spans ~9 key-bearing rules |
| structural | 3 | StringValue interpolation alt, orphaned interpolation rules, RawPrefix/Tag EBNF-internal orphan |
| semantic | 1 | block-comment greediness (edge); interpolation lexical-vs-structural tracked as structural row 7 + semantic consequence |
| **Total** | **101** | non-benign = 23 rows (breaking 19 + structural 3 + semantic 1) |

**Headline counts for M.1 planning:** 4 exercised breaking rows (2 already worked
around test-side: `timeout` kwarg via `step_limit`/`default_timeout`; OverrideEntry
colon pinned by test_ast.py:320); 15 latent breaking rows; exactly **one** divergence
inside the frozen persona surface (identityField); **zero** post-K/L grammar drift
(§3.7); **zero** NATOS grammar surface (§3.6).

**Top drift findings (severity-ordered):**

1. **[breaking/exercised] Reserved-word map/kwargs keys** — EBNF `ReferencePart`/`Identifier`
   accepts `timeout` (and 15 more) as kwarg/map keys; G4 `mapKey` rejects them
   (spec/chord.ebnf:48-49, 100-104 vs Chord.g4:961-1042). Root cause of the L.6 and
   L-Q9(c) `timeout` failures (Batch-L log:1181-1184); golden `input.chord:16` is
   pinned to the narrowed reality. Formal root cause: EBNF never excludes reserved
   spellings from `Identifier` (ebnf:17 vs 25-46).
2. **[breaking/latent] 16-word mapKey exclusion set** (Table B, §3.5.3): every
   key-bearing rule (mapEntry, resources/ingress/registry/kwargs, graphDirective,
   GenericBlockField) silently diverges on the same class — one decision fixes ~9 rows.
3. **[breaking/latent] 41 G4-only reserved words** (Table C, §3.5.4) break every
   EBNF-legal identifier/alias position (assembly aliases, expansion aliases, node
   and stage names, invocation targets). No current fixture collides, but the spec
   and parser disagree about the identifier language itself.
4. **[breaking/exercised] OverrideEntry alt1 colon** — G4 requires `:`
   (Chord.g4:906-907), EBNF alt1 has none (ebnf:735); the shipped fixture
   (test_ast.py:320) uses the G4 form, so EBNF is out of sync with tested reality.
5. **[breaking/latent] Required-colon fields with no EBNF colon production** —
   assembly `inputs`/`output(s)` (ebnf:677-681 vs g4:802-808) and node
   `models`/`execution`/`memory` (ebnf:725-728 vs g4:886-896): each grammar rejects
   what the other accepts, in both directions.
6. **[breaking/latent, frozen surface] `identityField`** — EBNF `Map` (ebnf:167) vs
   G4 `value` (g4:85-87): the single intra-persona divergence inside the Batch-K
   frozen baseline; needs explicit M.1 ratification (ratification R-1).
7. **[structural/latent] Dead interpolation rules** — `interpolatedString`,
   `interpolationContent`, `interpolation`, `formatSpec` (Chord.g4:937-951) are
   unreachable and the wrong shape (`IDENTIFIER COLON IDENTIFIER`) vs EBNF's
   `${…}/{{…}}` (ebnf:90-95); StringValue lost its InterpolatedString alternative.
8. **[semantic/latent] Interpolation is lexical, not grammatical** — EBNF promises
   grammar-level interpolation; G4 absorbs it into STRING_LITERAL/HEREDOC and the
   AST builder post-parses (test_ast.py:289-296). Same tokens, different meaning.
9. **[breaking/latent] GraphEdge G4-wider** — `(mapKey \| nameWithVersion)`
   endpoints (Chord.g4:830-832) vs EBNF `ReferencePart` only (ebnf:694): G4 accepts
   `Main@1.0 -> Sub`, EBNF doesn't.
10. **[breaking/latent] ScenaProviderEntry Map→value** (ebnf:514-518 vs g4:569-575)
    and **GraphDirective/GenericBlock dual drift** (key subset + value widening,
    ebnf:695,718-719 vs g4:834-836,870-872).
11. **[breaking/latent] Heredoc tag shape** — G4 `[A-Z_][A-Z0-9_]+` (2+ chars,
    `_`-first allowed) vs EBNF `UpperLetter{UpperLetter\|Digit\|"_"}` (1+ chars,
    `A-Z` first) (Chord.g4:1208 vs ebnf:113); EBNF `RawPrefix` orphan (ebnf:111).
12. **[benign] Tooling drift** — `ebnf_to_g4.py` and
    `generate_chord_g4_from_spec_dynamic.py` are live clobber hazards (§3.2);
    `reconcile_grammar.py` is keyword-only and PASS is necessary-not-sufficient.

### 3.9 Reconciliation plan for M.1 (diagnosis only — no mutations performed)

**Charter gates (binding):** M-R1 reopens the grammar gate only for the named
surfaces (session log §2); M-R2 absorbs cluster grammar into Batch M, superseding
L-R4; M-R3 forbids duplicating IR/grammar entities — new entities only where M.0
identifies a gap.

**Canonical artefact recommendation:** **EBNF is the language spec (semantic source
of truth); the G4 is a generated artefact whose body-of-truth is the static
generator's inline `grammar_text`** (`scripts/generate_chord_g4_from_spec.py:30`),
kept hash-pinned to the EBNF (`Chord.g4:4` + `ast_model_v2.json` `spec_sha256`). The
tooling already supports this contract: `rebuild_chord_parser.sh` gates on
`reconcile_grammar.py --check` (62-63), regenerates G4 + AST model from EBNF-hash
emitters (71-72), and runs ANTLR + round-trip sanity (83-106). The dynamic generator
must **not** become the emitter (§3.2 divergence verdict). What the tooling cannot
yet do is *structural* verification — that is step 3 below. If true structural
generation (EBNF→G4 emitter) is wanted, it is an ECOS follow-up, not M.1.

**Ordered steps:**

| # | Step | Scripts/tests touched | Risk |
|---|---|---|---|
| 1 | Ratify the artefact contract above; re-verify byte-identity of shipped G4 vs static template at M.1 start | none (policy) | LOW — verified true today (§3.1) |
| 2 | Retire/guard dead emitters: `ebnf_to_g4.py`, `generate_chord_g4_from_spec_dynamic.py`, `generate_chord_g4_from_spec.py.backup` — deprecate banner + archive/ or explicit opt-in env | scripts only; verify zero imports first | Low; eliminates the clobber-the-frozen-G4 hazard |
| 3 | Extend `reconcile_grammar.py` with structural checks: rule-set diff EBNF↔G4, alternative count/order per rule, colon-policy lint (the §3.4 inversion), mapKey ⊇ ReferencePart set assertion, orphan-rule detector (937-951), heredoc-tag regex parity. Gate stays in `rebuild_chord_parser.sh:62-63` | `reconcile_grammar.py`, `rebuild_chord_parser.sh` | Low-medium: lint must be tuned to fire only on ratified drift, else the hard gate blocks unrelated work |
| 4 | **Ruling: key/keyword surface.** Recommend widening G4 `mapKey` with the 13 word tokens of Table B (timeout, with, parallel, wait, aggregate, continue, partial, freeze, inheritance, visibility, imports, capabilities, override) to meet EBNF `ReferencePart`; keep true/false/null non-key (lex as literals). Alternative: narrow EBNF ReferencePart (churns the spec text) | `Chord.g4` regen via rebuild; spec unchanged | Medium: ALL(*) ambiguity shifts in `graphBlock` (edge vs directive) and `mapEntry` alt-prefixes must be re-checked by an ANTLR run + `chord-sanity`; scena surface touched (M-R1 ✓); persona bodies unaffected (explicit tokens) |
| 5 | Colon policy: ratify optional-colon uniformly; relax G4 `COLON`→`(COLON)?` at 802-808, 886-896, 907; add `[":"]` to EBNF at 677-681, 725-728, 735 — or ratify G4-required and mutate EBNF. Fixtures (test_ast.py:320) currently pin the colon form either way | EBNF + G4 + regen | Medium: touches assembly + node surfaces (M-R1 ✓); no golden AST-shape change expected (colon optional) — verify via `generate_ast_model_from_spec.py` diff |
| 6 | Orphan interpolation rules (Chord.g4:937-951): delete, or implement `${…}/{{…}}` structurally per EBNF 90-95. Product ruling required; current behavior is lexical absorption + AST-builder post-parse (test_ast.py:289-296) | G4 + maybe lexer | Medium: fixture pins current post-parse behavior; changing the story changes AST nodes |
| 7 | Heredoc tag parity: G4 `[A-Z_][A-Z0-9_]+` → `[A-Z][A-Z0-9_]*` (EBNF-shape) or amend EBNF to the G4 shape; `tests/chord/syntax/test_parser_diagnostics_xm2.py:135-143` must keep failing on `<<bad` either way | EBNF or G4 | Low; check goldens for 1-char/`_`-leading tags first (**UNKNOWN U4** — not surveyed) |
| 8 | `identityField` Map↔value (frozen persona surface, M-R1 reopened): align. Survey fixtures/goldens for non-map `identity:` values first (**UNKNOWN U4**). **Requires user sign-off (ratification R-1)** | EBNF or G4 + regen | Medium: any persona edit needs explicit sign-off; goldens may shift |
| 9 | GraphEdge `nameWithVersion` alt (g4:830-832) + ScenaProviderEntry Map→value (g4:569-575) + graphDirective/GenericBlock widths: ratify G4-wider into EBNF or narrow G4. Fixture usage of `@`-edges: **UNKNOWN U4** — survey `tests/` + examples before ruling | EBNF and/or G4 | Low-medium; graphDirective change interacts with step-4 ambiguity re-check |
| 10 | Regenerate + full gates: `reconcile_grammar.py --check` (extended) → `rebuild_chord_parser.sh` (backup→gate→regen→ANTLR→sanity) → `generate_ast_model_from_spec.py` | generated artefacts | Medium: ast_model_v2.json regen can ripple to IR consumers |
| 11 | Update contract tests: `tests/unit/test_ast.py` (only if step 4/5 fixtures change), `tests/test_g5_timeout_semantics.py` (unaffected by widen), `tests/chord/syntax/test_parser_diagnostics_xm2.py` (negative cases must stay negative), `tests/test_golden_ingestion.py` + `tests/golden/invocations/*` — L-Q9(c) canonical hash `b2aec57a…` (L log:1211) | tests | Medium: xm8 standing action — any pinned-file change needs the ratification step (L log:1215) |
| 12 | Goldens/manifest: if any step changes AST shapes for `input.chord`, regenerate L-Q9(c) goldens + re-pin xm8 entries (L log:1213-1215 protocol); x2021 pins `b58ea379…`/`f852eeb2…` (L log:1369-1370) unaffected unless envelope-shaped ASTs change | goldens | Medium-high if triggered: requires user ratification round |

**Persona-surface guard:** steps 4-9 must no-op on the frozen persona rules
(spec/chord.ebnf:124-303 ≡ Chord.g4:33-286) except step 8's ratified identityField
alignment; the extended reconcile lint (step 3) should pin the 26+12+8 persona rule
shapes verbatim as a freeze tripwire.

## 4. M.0.C — IR Surface Analysis

### 4.1 Inventory counts

| Module | Dataclasses/classes | Notes |
|---|---|---|
| `chord/ir/types.py` | **78 classes** (+1 alias `PipeCallIR`, +4 provenance constants, +4 provenance helper functions), L1-1101 | ValueIR family 13, structure 22, entity-authored 8 (Assembly/Persona/Cluster/Chorus/Scena/Profile/Posture/ChordFile), Effective family 20, stage-family 8, misc 7 |
| `chord/ir/` companions (8 files) | ~45 classes/functions: IRBuilder, EffectiveIRBuilder + 7 error classes + GovernanceDiagnostic(Code) + ResolutionContext + ScenaRegistry; raising (3 public + 8 helpers); inheritance (6 + 5 errors); normalizer (1 + 10 errors); audit_consistency (3); validator (1 + 20 error subclasses); interpolation_validator (2); filter/pipe registries (not class-deep, UNKNOWN detail U2) | machinery, no new IR entities |
| `chord/pipeline_v2/` (12 files) | **25 surfaces**: 22 dataclasses (19 in types.py, 3 in assembly_lowering.py incl. ScenaIRWithPersonaMetadata) + 4 error/validator/report classes | includes the 2 ruled duplicates + V2 shadow family |
| `chorais/chorais/natos/` | **12** (v1: 6 incl. NatosEnvelopeType; v2: 6 incl. duplicate NatosEnvelopeType) | transport containers, not IR |
| `chorais/chorais/runtime/` (7 key files inventoried) | **~55 structures**: executable_plan 5+1 builder+3 errors; runtime_classes ~19; runtime_loop_v2 3+2 errors; hydration 9 structures + RuntimeHydrationLayer + 6 errors; envelope 2 + 6 errors; provider_binding_v1 5; provenance_certification 3; provenance_chain (bundle builders; types from replay_contract — UNKNOWN detail) | + runtime_trace_schema.json (5 required fields, 39 event kinds, 9 sources) |
| `chorais/chorais/scena/` | **~40 classes**: ast 7, expanded 6, canonical 9, compiled 8, execution_envelope 10, canonicalisation (engine/pass/context/errors/_MetadataDecision) 7, errors 1, ingestion 1 | IR-adjacent semantic surfaces |
| `cognition/` (4 key files) | **16**: engine/contracts 8, cluster/model 1 (ClusterDefinition wrapping ClusterModel), registry/resolve 4 (ParsedReference + 3 errors), registry/chord_adapter 1 error, provider/base 2 (LLMClient, ProviderError) | engine contracts, no IR entities |
| **Total** | **~215 named surfaces** across 6 domains | duplicates: 2 ruled pairs + 5+ additional same-name collisions + V2 projection family |

UNKNOWN / not verified in depth: `filter_evaluator.py`, `filter_registry.py`,
`pipe_registry.py` internals (U2); `tests/replay_golden/` scenario coverage;
`tests/test_golden_runtime.py` coverage role (exists — errata E1; U5); golden
fixture drift vs current pipeline (tests not run per M-S1).

### 4.2 Template D — IR Surface Map

#### 4.2.1 `chorais/chord/ir/types.py` — authoritative compile-time IR (L1-1101, 78 classes + 1 alias)

Provenance preamble: `PROVENANCE_AUTHORED/_DERIVED/_INJECTED` constants at
`chorais/chord/ir/types.py:69-71`; helpers `is_injected` L183-185,
`tag_derived` L188-196, `tag_derived_mapping` L199-201, `strip_injected_values`
L204-212. `__all__` at L1025-1101.

| # | IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|---|
| 1 | `ValueIR` | types.py:74-78 | Base class for all authored/derived/injected values; carries `provenance: str` (kw_only, compare=False, repr=False) | — | provenance is a bare `str`, not a `Literal` | Amend to `Literal["authored","derived","injected"]` (existing-class amendment, no new type) |
| 2 | `ScalarIR` | types.py:81-82 | Marker base for scalar values | — | — | Keep |
| 3 | `StringIR` | types.py:85-87 | `value: str` | — | — | Keep |
| 4 | `NumberIR` | types.py:90-92 | `value: float \| int` | — | — | Keep |
| 5 | `BooleanIR` | types.py:95-97 | `value: bool` | — | — | Keep |
| 6 | `NullIR` | types.py:100-102 | Empty scalar | — | — | Keep |
| 7 | `ListIR` | types.py:105-107 | `items: list[ValueIR]`; empty ListIR = explicit-remove in inheritance (inheritance.py:80-81) | — | — | Keep |
| 8 | `MapIR` | types.py:110-112 | `entries: dict[str, ValueIR]`; also carries `_conflicts` conflict records (K.2) | overlaps pipeline_v2 raw dicts | — | Keep |
| 9 | `ReferenceIR` | types.py:115-117 | `path: list[str]` dotted reference | — | — | Keep |
| 10 | `FilterCallIR` | types.py:120-125 | Interpolation filter invocation: `name`, `args: list[ValueIR]` | `PipeCallIR` alias types.py:129 | dual naming (filters/pipes) | Keep; retire `PipeCallIR` alias in M.2 (R10) |
| 11 | `InterpolationIR` | types.py:132-162 | `reference: ReferenceIR`, `format`, `filters: list[FilterCallIR]`; custom `__init__` accepts legacy `pipes=` | `pipes` property alias L157-162 | — | Keep |
| 12 | `InterpolatedStringIR` | types.py:165-167 | `parts: list[str \| InterpolationIR]`, ValueIR subclass | — | — | Keep |
| 13 | `HeredocIR` | types.py:170-176 | `tag`, `raw`, `terminator`, `content`, `interpolations` | — | — | Keep |
| 14 | `NameVersionRef` | types.py:215-228 | `name@version` reference (EBNF NameWithVersion); `from_string` L225-228 | overlaps `UseIR`, `DependencyIR`, NameVersionRef-shaped dicts | — | Keep |
| 15 | `UseIR` | types.py:231-236 | `kind: Literal["persona","cluster","assembly"]`, name/version/alias — persona/cluster/assembly uses block | overlaps `DependencyIR` (scena/chorus form) | two uses-block shapes | Unify or document the persona-vs-scena split in M.1 grammar inventory |
| 16 | `EdgeIR` | types.py:239-242 | `source`, `target` — graph edge | overlaps `DependencyEdgeIR` (stage wait edges) | distinct semantics — keep both | Keep |
| 17 | `GraphDirectiveIR` | types.py:245-249 | graph directive: `name`, `reference`, `params` | — | — | Keep |
| 18 | `EventRouteIR` | types.py:252-256 | `event`, `target`, `source="any"` | — | — | Keep |
| 19 | `ErrorRouteIR` | types.py:259-262 | `source`, `target` | — | — | Keep |
| 20 | `HookIR` | types.py:265-268 | `name`, `body: dict[str, ValueIR]` | — | — | Keep |
| 21 | `SignalIR` | types.py:271-274 | `name`, `description` | — | — | Keep |
| 22 | `NodeIR` | types.py:277-289 | Graph node: `id`, `using`, args/routing/providers/models/execution/memory, generic_blocks, hooks, signals | — | — | Keep |
| 23 | `GraphIR` | types.py:292-298 | nodes/edges/directives/event_routes/error_routes | overlaps `NormalizedGraph` (L565-572, effective form) | — | Keep both (authored vs normalized) |
| 24 | `OverrideIR` | types.py:301-306 | `target_kind`, `target_name`, `target_version`, `fields` — assembly override | — | — | Keep |
| 25 | `ExpansionDependencyIR` | types.py:309-314 | category/name/version/alias for expansion deps | overlaps `DependencyIR` | near-shape duplicate | M.1: consider converging on DependencyIR (needs grammar check) |
| 26 | `ExpansionIR` | types.py:317-324 | expansion decl: name/version/category/fields/uses/profile | — | — | Keep |
| 27 | `ProfileDefinitionIR` | types.py:327-348 | profile: identity/governance/compatibility/metadata + `pretty()` | overlaps `GovernanceEnvelopeIR` keys | — | Keep |
| 28 | `PostureDefinitionIR` | types.py:351-372 | posture: requires/forbids/defaults/compatibility/metadata + `pretty()` | — | — | Keep |
| 29 | `GovernanceEnvelopeIR` | types.py:375-411 | Shared governance envelope: posture_ref, profiles, 9 dict surfaces + `pretty()` | embedded in all 5 Effective entities | — | Keep — this is the governance-envelope carrier |
| 30 | `AssemblyIR` | types.py:414-440 | **Authored assembly IR** (grammar-facing): 23 fields incl. inputs/outputs/uses/graph/nodes/overrides/hooks/signals/memory/metadata + H.3.3 merge_report/conflicts/inheritance_traces | **DUPLICATE NAME** with pipeline_v2/assembly_lowering.py:84-102 | — | M.2 R1: rename the pipeline_v2 twin |
| 31 | `PersonaIR` | types.py:443-466 | **Authored persona IR** (Batch K contract, 7 canonical surfaces: cognition/config/overrides/imports/inheritance/visibility/capabilities + K.1 identity/governance/compatibility/profile). Comment L445-452: no `uses` field — uses merges resolve into cognition/config | **DUPLICATE NAME** with pipeline_v2/assembly_lowering.py:31-53 | — | Authoritative; M.2 R1 renames the twin |
| 32 | `ClusterIR` | types.py:469-484 | Cluster authored IR — identical surface shape to PersonaIR (cognition/config/…) | mirrors PersonaIR 1:1 | — | Keep; candidate for shared-base refactor (low priority) |
| 33 | `PersonaEffectiveIR` | types.py:487-514 | Resolved persona: `fields` (merged cognition+config) + 7 `persona_*` mirrors + governance_envelope + `pretty_governance()` | overlaps `GovernanceEnvelopeIR`; naming uses **suffix** convention | — | Keep (naming ruling R4) |
| 34 | `ClusterEffectiveIR` | types.py:517-533 | Resolved cluster — same shape as PersonaEffectiveIR minus persona_* mirrors | — | — | Keep |
| 35 | `EffectiveAssemblyIR` | types.py:536-562 | Resolved assembly: uses→`dict[str, NameVersionRef]`, graph `GraphIR \| NormalizedGraph`, H.3.3 merge reporting. **Prefix** convention | naming inconsistency vs #33/#34 | — | M.2 R4: rename → `AssemblyEffectiveIR` |
| 36 | `NormalizedGraph` | types.py:565-572 | adjacency + reverse_adjacency effective graph | overlaps GraphIR | — | Keep |
| 37 | `AssemblyRefIR` | types.py:575-581 | alias/name/version ref in chorus | overlaps UseIR/NameVersionRef | third name-shape variant | M.1 grammar inventory: document aliasing rules |
| 38 | `RoutingIR` | types.py:584-586 | `values: dict[str, ValueIR]` wrapper | thin wrapper family (#39-43) | — | Keep (grammar-anchored) |
| 39 | `ProviderConfigIR` | types.py:589-591 | `values: dict[str, ValueIR]` — provider config is a **bare value map**, no provider identity/version/capability fields | "ProviderIR" concept — see §4.5 | identity lives elsewhere (runtime ProviderRef, provider_binding_v1) | Map-and-extend (C-Q1): extend here or amend `ProviderRegistryRecordV1`; do NOT create ProviderIR |
| 40 | `MemoryConfigIR` | types.py:594-596 | `values` wrapper | — | — | Keep |
| 41 | `SafetyConfigIR` | types.py:599-601 | `values` wrapper | — | — | Keep |
| 42 | `ExecutionFlagsIR` | types.py:604-606 | `values` wrapper | — | — | Keep |
| 43 | `MetadataIR` | types.py:609-611 | `values` wrapper | overlaps 6 other metadata surfaces (see §4.7) | — | Keep |

| 44 | `ResourceCategoryIR` | types.py:614-617 | `name`, `entries: dict[str, ScalarIR]` | — | — | Keep |
| 45 | `ResourcesIR` | types.py:620-622 | `categories: dict[str, ResourceCategoryIR]` | — | — | Keep |
| 46 | `IngressEntryIR` | types.py:625-628 | `name`, `fields: dict[str, ScalarIR]` | — | — | Keep |
| 47 | `IngressIR` | types.py:631-633 | `entries` | — | — | Keep |
| 48 | `ArtifactPatternIR` | types.py:636-639 | `kind`, `pattern` | — | — | Keep |
| 49 | `AllowIR` | types.py:642-644 | `patterns: dict[str, ArtifactPatternIR \| list[…]]` | AllowIR/DenyIR twins | — | Keep |
| 50 | `DenyIR` | types.py:647-649 | same shape as AllowIR | — | — | Keep |
| 51 | `RegistryOverlayIR` | types.py:652-654 | `entries: dict[str, ScalarIR]` | — | — | Keep |
| 52 | `RunChorusIR` | types.py:657-660 | name/version run target | — | — | Keep |
| 53 | `InvocationIR` | types.py:663-676 | kind/target/arguments/source_order + J.3 `dsl_name` + J.2 `seq`/`logical_tick` | near-dup `InvocationIRv2` (pipeline_v2/types.py:57-61) | — | Authoritative; V2 is a projection (M.2 R2) |
| 54 | `TransitionIR` | types.py:679-685 | `kind: Literal["goto","when","on_error"]`, target_stage, predicate, source_order, origin | field-identical to `RuntimeTransition` (hydration.py:358-369); 3 predicate vocabularies exist (see §4.7) | — | Keep; unify predicate vocabulary (M.2 R6) |
| 55 | `WithBlockIR` | types.py:688-693 | aggregate with-blocks scoped to personas | — | — | Keep |
| 56 | `AsBlockIR` | types.py:696-707 | `as tool { … }` typing anchor, flattened at lowering | — | — | Keep |
| 57 | `StageGovernanceIR` | types.py:710-712 | `metadata` wrapper | — | — | Keep |
| 58 | `DependencyEdgeIR` | types.py:715-726 | typed wait edge: target_stage/seq/barrier/source_order | overlaps `wait_for` list on StageIR (L757) | dual representation by design (docstring L717-721) | Keep |
| 59 | `ConcurrencyDeterminismIR` | types.py:729-736 | SC-1…SC-7 determinism scoring | — | — | Keep |
| 60 | `StageIR` | types.py:739-776 | Stage: invocations/transitions/governance + G.2 raising flags + G.3/G.4/G.5 semantics + J.2/J.3 determinism + replay_metadata | near-dups: `StageIRv2`, `RuntimeStage`, `ExecutableStage`, `CanonicalStage`, `ExecutionStage`, `StageAST`, `ExpandedStage`, `SemanticStageV2` | — | Authoritative authored form; lifecycle documented in M.2 R6 |
| 61 | `DependencyIR` | types.py:779-813 | scena/chorus uses ref: dependency_type/name/version/alias; legacy `kind=` alias accepted (L793-813) | overlaps `UseIR`, `ExpansionDependencyIR`, `NameVersionRef` | legacy alias in constructor | Keep; grammar contract test in M.1/M.6 |
| 62 | `ChorusIR` | types.py:816-835 | Top-level chorus decl: assemblies/routing/providers/memory/safety/execution/uses/metadata + K.1 governance keys + concurrency_determinism | — | — | Keep |
| 63 | `ChorusEffectiveIR` | types.py:838-862 | Resolved chorus (suffix convention) | — | — | Keep |
| 64–74 | `ResourceCategoryEffectiveIR`, `ResourcesEffectiveIR`, `ProviderConfigEffectiveIR`, `MemoryConfigEffectiveIR`, `SafetyEffectiveIR`, `IngressEntryEffectiveIR`, `IngressEffectiveIR`, `AllowEffectiveIR`, `DenyEffectiveIR`, `RegistryOverlayEffectiveIR`, `RunChorusEffectiveIR` | types.py:865-920 | Effective mirrors of #44-52 — field-identical to authored twins except `SafetyEffectiveIR` drops "Config" from the name | suffix naming inconsistency (Safety drops Config, Provider/Memory keep it) | — | Keep; naming note in §4.7 |
| 75 | `ScenaArtifactGraphEffectiveIR` | types.py:923-928 | personas/clusters/assemblies/choruses lists | — | — | Keep |
| 76 | `ScenaEffectiveIR` | types.py:931-963 | Resolved scena: resources/providers/memory/safety/ingress/allow/deny/registry/run/stages/entry_stage/uses/artifact_graph/metadata/governance_envelope + H.3.3 + ORD/SC/RPL fields | umbrella of the Effective family | — | Keep |
| 77 | `ScenaIR` | types.py:966-1005 | Authored scena decl (mirrors ChorusIR shape + stage semantics + G.2 raising flags block_presence) | overlaps `ScenaIRv2`, `ScenaIRWithPersonaMetadata` | — | Authoritative |
| 78 | `ChordFileIR` | types.py:1008-1022 | Root container: personas/clusters/assemblies/profiles/postures/expansions/choruses/scenas | — | — | Keep |
| — | `PipeCallIR` | types.py:129 | Legacy alias `= FilterCallIR` | alias, not a class | — | Retire in M.2 (R10) |

**Companions in `chord/ir/`** (machinery, not new entities):

| Module | Contribution | Ref |
|---|---|---|
| `builder.py` | `IRBuilder` — AST→IR orchestrator (`build_file_ir`, `build_persona_ir`, `build_cluster_ir`, `build_assembly_ir`); J.3 DSL-name mapping helpers `_is_capitalcase_dsl_name` L92-99, `_dsl_name_to_provider_id` L102-112 | chord/ir/builder.py:117-127 |
| `effective_builder.py` | `EffectiveIRBuilder` — validated IR → Effective IR (L287-297); `build_effective_persona` L2188, `build_effective_cluster` L2268, `build_effective_assembly` L2328, `build_chorus_effective_ir` L2441, `build_scena_effective_ir` L3074; `ResolutionContext` L249-253; `ScenaRegistry` protocol L256-265; `GovernanceDiagnostic` L160-170 + `GovernanceDiagnosticCode` L141-151 + 15 error classes L117-221. This is where `tag_derived_mapping` provenance tagging is applied at profile/posture resolution | chord/ir/effective_builder.py |
| `raising.py` | IR→Chord raising: `raise_chord_file` L60-70, `raise_persona_to_chord` L87-97 (**provenance enforcement**: strips INJECTED via `strip_injected_values`, L105-109; Addendum 7 §4 no-uses-reconstruction), `raise_scena_to_chord` L198-208, stage/invocation/transition/value/resources raisers L316-566. L-Q1 retrofit applied here (stage-key asymmetry fix, see §4.6) | chord/ir/raising.py |
| `inheritance.py` | Persona inheritance: `InheritanceRegistry` L58-68, `PersonaEntry` L44-47, `InheritanceResult` L51-54, `_merge_values` L84-94, `build_effective_persona_with_inheritance` L154-164; 5 error classes L23-40; explicit-remove = empty ListIR L80-81 | chord/ir/inheritance.py |
| `normalizer.py` | `GraphNormalizer` L67-77 for `EffectiveAssemblyIR` → `NormalizedGraph`; 10 error classes L19-64 | chord/ir/normalizer.py |
| `audit_consistency.py` | `ConsistencyAuditor` L53-63 (`audit_scena`), `ConsistencyIssue` L25-30, `StageGraphAnalysis` L34-44, `audit_ir_equivalence` L447-457 (IR1↔IR2 equivalence used by round-trip verification) | chord/ir/audit_consistency.py |
| `validator.py` | `IRValidationIssue` L61-65, `IRValidationError` L68-72 + 20+ typed subclasses (chorus/scena trees L103-144) | chord/ir/validator.py |
| `interpolation_validator.py` | `InterpolationValidator` L83-93, `InterpolationValidationError` L71-80 | chord/ir/interpolation_validator.py |
| `filter_evaluator.py`, `filter_registry.py`, `pipe_registry.py` | Filter/pipe execution + registries (support machinery; not IR entity holders — not deeply inventoried, UNKNOWN U2) | chord/ir/ |

#### 4.2.2 `chord/pipeline_v2/` — shadow V2 IR family + assembly lowering

| IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|
| `PersonaIR` | chord/pipeline_v2/assembly_lowering.py:31-53 | H.1/H.2 normalized persona **metadata record**: `name`, `extends`, `metadata: Dict[str,Any]`, `injected_keys: Set[str]`, `to_dict()`; frozen | **DUPLICATE NAME** with types.py:443-466 — different semantics | predates Batch K 7-surface contract | M.2 R1: rename (e.g. `PersonaResolutionRecord`) — M-R3/C-Q1 |
| `ScenaIRWithPersonaMetadata` | assembly_lowering.py:56-81 | Intermediate: name/version/stages/persona_metadata/personas | name-collision-ish with `ScenaIR` but distinct name | — | Rename in R1 for clarity (lower risk) |
| `AssemblyIR` | assembly_lowering.py:84-102 | Lowered-assembly **container**: personas + scenas + defaults_applied; frozen | **DUPLICATE NAME** with types.py:414-440 — different semantics | holds no graph/nodes/uses | M.2 R1: rename (e.g. `AssemblyLoweringResult`) |
| `AssemblyLoweringError`, `PersonaResolutionError`, `ScenaNormalizationError` | assembly_lowering.py:109-121 | error types (subclass `ChordParseError`) | — | — | Keep |
| `PersonaMetadataValidator` | assembly_lowering.py:157-266 | whitelist validation, type-conflict detection, registry defaults | — | — | Keep |
| `ErrorEnvelopeV2` | chord/pipeline_v2/types.py:6-13 | code/family/message/semantic_boundary/determinism_profile_id | overlaps `CanonicalError` (scena + runtime TypedDict) | — | Keep; note in §4.7 |
| `DistributedLineageV2` | types.py:16-23 | partition/lease/commit/reconcile/replay keys + vector | — | — | Keep |
| `DeterminismMetadataV2` | types.py:26-31 | profile_id/ordering_profile/canonicalization_version/replay_mode | — | — | Keep |
| `PersonaMetadataV2` | types.py:34-38 | persona_id/policy_version/scope | — | — | Keep |
| `CapabilityMetadataV2` | types.py:40-44 | capability_id + `provider_candidates: tuple[str,…]` | provider-binding concept (see §4.2.6) | — | Keep |
| `MetadataV2` | types.py:46-53 | schema_version + governance/replay/diagnostics/extra | overlaps 7 metadata surfaces | — | Keep |
| `InvocationIRv2` | types.py:56-61 | kind/target/arguments/source_order — **frozen projection of `InvocationIR`** that drops `dsl_name`, `seq`, `logical_tick` | near-duplicate of types.py:663-676 | fidelity loss vs authoritative IR | M.2 R2: make V2 a projection/regenerate from one definition |
| `TransitionIRv2` | types.py:64-69 | kind/target_stage_id/predicate/source_order | near-dup of `TransitionIR` (renames target_stage→target_stage_id) | — | R2 |
| `StageIRv2` | types.py:72-79 | id/name/source_order + tuple invocations/transitions + governance dict | near-dup of `StageIR` (loses all G.2/G.3/J.x metadata) | — | R2 |
| `ScenaIRv2` | types.py:82-94 | name/version/entry_stage_id/run_target/stages + MetadataV2/Persona/Capability/Distributed/Determinism + errors | near-dup of `ScenaIR` | — | R2 |
| `EffectiveInvocationIRv2` / `EffectiveTransitionIRv2` / `EffectiveStageIRv2` | types.py:97-120 | field-identical to the non-Effective V2 twins (identity copy) | **intra-file duplication** — Effective* is structurally identical to base V2 | — | R2: collapse unless a real effective-phase divergence exists |
| `EffectiveScenaIRv2` | types.py:123-135 | field-identical to `ScenaIRv2` | near-dup of `ScenaEffectiveIR` (concept) | — | R2 |
| `SemanticInvocationV2` / `SemanticTransitionV2` / `SemanticStageV2` / `SemanticScenaV2` | types.py:138-168 | third projection of the same stage family (semantic layer) | three parallel representations of stage semantics in one package | — | R2 |
| `CompilerPipelineV2Result` | types.py:171-177 | ir_v2 + effective_ir_v2 + semantic_scena_v2 + 2 envelopes | — | — | Keep |
| `SemanticDiagnosticV2`, `SemanticEnforcementReportV2` | chord/pipeline_v2/semantic_enforcement.py:13-28 | diagnostics + grouped report | — | — | Keep |
| `CompilerPipelineV2Error` | chord/pipeline_v2/errors.py:31-34 | wraps `ErrorEnvelopeV2` | — | — | Keep |
| lowering/projection/handoff/pipeline/ordering | assembly-lowering-free modules: `lower_scena_ir_to_ir_v2` (lowering.py:162-172), `project_ir_v2_to_effective_ir_v2` (projection.py), `project_effective_ir_v2_to_semantic_scena` (semantic_projection.py), `build_scena_evaluator_envelope`/`build_evaluator_runtime_envelope` (handoff.py:7-59), `compile_scena_ir_v2`/`compile_scena_ast_v2` (pipeline.py:11-40), canonical json/digest (ordering.py:19-28) | functions, no new entities | — | — | Keep |

Package exports (`chord/pipeline_v2/__init__.py:1-48`) expose the V2 family
publicly — renames in R2 are API-visible.

#### 4.2.3 Envelope IR surfaces — `chorais/chorais/natos/`

| IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|
| `NatosEnvelopeKind` | chorais/natos/natos_envelope.py:24-33 | 8 top-level families | — | — | Keep |
| `NatosEnvelopeType` **(v1)** | natos_envelope.py:36-99 | ~40 subtype members | **DUPLICATE NAME** with v2 (below) | — | M.2 R3: single-source the enum |
| `HydrationMode`, `HydrationPolicy` | natos_envelope.py:102-106, 145-151 | reference resolution strategy | — | — | Keep |
| `NatosFragment` | natos_envelope.py:113-138 | composable fragment: `fragment_kind` ("governance"/"provenance"/…), `data` | fragment kinds overlap GovernanceEnvelopeIR surface names | — | Keep (transport) |
| `NatosEnvelope` | natos_envelope.py:158-404 | **transport container**: envelope_kind/type, deterministic `id`, `trace_hash`, `natos_version="1.0.0"`, `envelope_version`, metadata/payload dicts, fragments, `abyss_ref`; canonical hash L230-236; versioning methods L297-404 | carries name-bearing/version fields (`envelope_version`, `fragment_versions`) but NOT IR semantics | — | Classify: **transport container, not IR** (verdict below) |
| `NatosEnvelopeType` **(v2)** | chorais/natos/natos_envelope_v2.py:32-43 | re-declared enum, only 10 members (runtime.success/error/replay, language.explain/trace, governance.report, abyss.store/get/list) | **same name, divergent member set** vs v1 | silent divergence risk | M.2 R3 |
| `LLMProvider` | natos_envelope_v2.py:49-56 | provider/model pair | overlaps provider identity surfaces | — | Keep (transport) |
| `MeshMetadata`, `SystemMetadata`, `GovernanceMetadata` | natos_envelope_v2.py:63-130 | mesh/system/compliance metadata | `GovernanceMetadata` name overlaps governance envelope semantics | — | Keep |
| `NatosEnvelopeV2` | natos_envelope_v2.py:137-371 | canonical v2 envelope: execution_id/trace_id/namespace/engine_id/llm_providers/fragment_versions(scena, ir, effective_ir, runtime, governance)/abyss_refs/governance/runtime_result/source_file | embeds `runtime_result` + `governance` — serialized shadows of runtime/governance surfaces | — | Keep as transport; do NOT treat as IR |

**Classification verdict:** natos envelopes are **transport containers, not IR
surfaces**. They carry identity/versioning fields (`envelope_version`,
`fragment_versions`, `trace_hash`/`trace_id`, `natos_version`) and governance status
blocks, but they do not restate IR semantics structurally — `payload`/
`runtime_result` are opaque `Dict[str, Any]`. The one true duplication is the
`NatosEnvelopeType` enum re-declaration. Fragment kinds (`"provenance"`,
`"governance"`, `"safety"`, `"ingress"`, `"cluster"` at natos_envelope.py:120)
mirror IR surface *names* but as untyped data.

#### 4.2.4 Runtime structures — `chorais/chorais/runtime/`

| IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|
| `PredicateIR` | runtime/executable_plan.py:24-34 | Runtime predicate normal form: `kind: PredicateKind` (`always\|conditional\|error\|never`, L21), `expression`, `raw`; validated in `__post_init__`; built by `_normalise_predicate` L130-139 from `CanonicalTransition` | "RuntimeIR" concept — see §4.5; `TransitionIR.predicate: str` (types.py:683) is the authored predicate; `CanonicalTransition.type/condition` (scena/canonical.py:350-361) is the canonical one | — | Keep; this is the amendable runtime carrier |
| `ExecutableTransition` | executable_plan.py:42-56 | transition_id/from/to/predicate_ir/priority | overlaps `Transition` (runtime_classes.py:424-435, condition_id form) | two runtime transition types | Keep; document the split (policy vs graph) |
| `StagePolicy` | executable_plan.py:68-86 | timeout/retries/tool-calls/circuit-breaker per stage | — | — | Keep |
| `ToolPolicy` | executable_plan.py:89-105 | allowed/rate-limit/constraints/sensitivity | — | — | Keep |
| `ExecutablePlanBuilder` | executable_plan.py:147-193 | CanonicalScena + PersonaRuntimeContext → ExecutablePlan (deterministic) | — | — | Keep |
| `ExecutablePlan`, `ExecutableStage`, `Transition`, `PersonaRuntimeContext`, `CapabilityProfile`, `RuntimeClock`, `RuntimeState`, `ToolInvocationRequest`, `ToolInvocationResult`, `StageResult`, `NextStep`, `ProviderResponse`, `RuntimeGovernanceMetadata`, `ProviderRef`, `PipeRef`, `PersonaContext`, `ClusterContext`, `RuntimeStep` | runtime/runtime_classes.py:151-609 (outline) | canonical runtime plan/state/tool/provider structures; `ProviderRef` L325-332 (name/namespace/metadata); `RuntimeGovernanceMetadata` L296-305 (governanceId/schema_version/namespace/policySet) | `ProviderRef` + `ProviderResponse` = runtime provider identity surfaces (see §4.2.6) | — | Keep |
| `RuntimeLoopV2Request` | runtime/runtime_loop_v2.py:77-87 | execution_intent/effective_ir/runtime_context/determinism_profile/persona_context/route_candidates/invocation_budget/replay_mode/replay_reference | consumes dicts, not typed IR | — | Keep |
| `RuntimeLoopV2Result` | runtime_loop_v2.py:90-98 | state/run_id/phase_timeline/errors/**result_envelope/replay_envelope/debug_envelope** (Mapping envelopes) | envelope-as-dict, not typed | — | Keep |
| `RuntimeLoopV2Error` | runtime_loop_v2.py:69-74 | code/message/phase/metadata | — | — | Keep |
| `IntakeContractErrorV2`, `ReplayModeErrorV2` | runtime_loop_v2.py:764-781 | typed loop errors | — | — | Keep |
| `HydrationLogEntry` | runtime/hydration.py:154-165 | step/resolved_object/**provenance**/ordering_index | — | — | Keep |
| `RuntimeProviderInstance` | hydration.py:177-188 | hydrated provider (alias, provider_name, config, adapter) — "not an IR descriptor" per docstring | runtime counterpart of ProviderConfigIR | — | Keep |
| `RuntimePersona` | hydration.py:196-292 | K.4 hydrated persona from PersonaIR/PersonaEffectiveIR; `overrides["_conflicts"]` never hydrated (docstring L203-207) | hydrated mirror of PersonaIR/PersonaEffectiveIR | — | Keep |
| `RuntimePersonaContext`, `RuntimeSafetyGuard`, `RuntimeResourceHandle` | hydration.py:294-351 | hydrated persona/safety/resource | — | — | Keep |
| `RuntimeTransition` | hydration.py:358-369 | kind/target_stage/predicate/source_order/origin — **field-identical re-declaration of `TransitionIR`** (types.py:679-685) | identical-fields duplicate | — | M.2 R7: import TransitionIR or record why a re-declaration is required |
| `RuntimeStage` | hydration.py:378-389 | id/name/invocations/transitions/source_order/origin | reduced StageIR | — | Keep |
| `RuntimeScena` | hydration.py:400-498 | hydrated scena: providers/persona/safety/resources/stages/transition_graph + parent_chain/origins/conflicts/inheritance_traces/hydration_logs; `to_canonical_dict` L465-498 | runtime counterpart of ScenaEffectiveIR (hydration pipeline `ScenaEffectiveIR → RuntimeScena`, RuntimeHydrationLayer L628-638) | — | Keep |
| `RuntimeTraceEvent` (TypedDict) | runtime/runtime_classes.py:151-156 | event_id/event_kind/source/logical_time/metadata | — | — | Keep |
| `runtime_trace_schema.json` | runtime/runtime_trace_schema.json:1-86 | JSON schema: 5 required fields; `event_kind` enum of **39** values (L21-62); `source` enum of 9 values (L66-76) | RuntimeTraceEvent TypedDict is the code-side twin | — | Keep; Batch L relocated it here (canonical `chorais/runtime/runtime_trace_schema.json` + docs mirror — Batch-L log §9 criterion 5) |
| `ExecutionEnvelope` + `EnvelopeHydrationLogEntry` | runtime/envelope.py:79-90, 56-67 | RuntimeScena → ExecutionEnvelope wrapper (identity/determinism/lineage/governance/diagnostics; new vs replay modes) | overlaps natos envelopes conceptually (different layer) | — | Keep |
| `ProviderRegistryRecordV1`, `ProviderBindingEnvelopeV1`, `ProviderBindingResultV1`, `DefaultProviderBindingV1`, `ProviderBindingErrorV1` | runtime/provider_binding_v1.py:28-59, 100-111, 62-72 | **capability/provider binding authority**: registry record (provider_id/name/version/capabilities/enabled/params), binding envelope (provider_name/version/capability/params), binding result | the "ProviderIR"-adjacent surfaces (see §4.2.6) | — | Keep; candidate amend-target for provider semantics (C-Q1) |
| `CertificationProvenanceEntry`, `CertificationProvenanceChain`, `ProvenanceEnricher` | runtime/provenance_certification.py:13-94, 154-164 | certified provenance chain (entry_id/operation_id/timestamp/operator/certificate binding; chain hash) | runtime provenance domain (see §4.2.7) | — | Keep |
| `provenance_chain.py` | runtime/provenance_chain.py:43-591 | builds/compares `ProvenanceBundle` (IdentityChain, GovernanceDecisionChain, OperationalEventChain, RestartEventChain, LoweringEventChain, ProviderSelectionChain) from `RuntimeAuditRecord`; replay equivalence checks | see §4.2.7 | — | Keep |

#### 4.2.5 Semantic pipeline structures — `chorais/chorais/scena/` (IR-adjacent)

Bridge: `chord/bootstrap/chord_to_scena.py` — `chord_to_scena(source)` (L165-175):
parse → IRBuilder → ScenaEffectiveIR (via `EffectiveIRBuilder.build_scena_effective_ir`)
→ `ScenaAST.from_effective_ir` (scena/ast.py:208-218) → validate → canonicalise →
`CanonicalScena`. Reverse direction: `ScenaEffectiveIR` is built from `ScenaIR` by
effective_builder.py:3074-3078.

| IR Surface | Location | Semantics | Relationship to chord/ir |
|---|---|---|---|
| `ScenaAST`, `StageAST`, `TransitionAST`, `OverlayAST`, `ExpansionAST`, `MetadataAST`, `VersionAST` | scena/ast.py:36-176 | parse-tree-level scena with frozen mappings; `ScenaAST.from_effective_ir` (L208-218) reconstructs AST **from ScenaEffectiveIR** — the Effective→semantic bridge | semantic-side counterpart of ScenaIR/ScenaEffectiveIR |
| `ExpandedScena`, `ExpandedStage`, `ExpandedTransition`, `ExpandedMetadata`, `ExpansionOrigin`, `ExpansionTraceEntry` | scena/expanded.py:18-170 | post-macro-expansion form | parallel lifecycle, no ValueIR typing (plain mappings) |
| `CanonicalScena`, `CanonicalStage`, `CanonicalTransition`, `CanonicalMetadata`, `CanonicalVersion`, `CanonicalOrigin`, `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError` | scena/canonical.py:121-394 | "Canonical Internal Representation (CIR) — the semantic normal form of a scena" (L383-394); CanonicalStage has typed IO ports (L205-216) and CanonicalOrigin provenance ("ast/overlay/expansion/inheritance", L150-161) | **this is the de-facto "RuntimeIR"-adjacent semantic surface consumed by `ExecutablePlanBuilder`** (executable_plan.py:7,155) |
| `ExecutionPlan`, `ExecutionStage`, `ExecutionTransition`, `ExecutionVersion`, `ExecutionOrigin`, `ExecutionMetadata`, `ExecutionMetadataContract`, `HaltingRule` | scena/compiled.py:29-258 | "Fully compiled scena — the only scena structure consumed by the runtime" (L247-258) | runtime-facing compiled form |
| `ExecutionContext`, `ExecutionProvenance`, `ExecutionEnvelopeSeal`, `EnvelopeSealingMetadata`, `EvaluatorEnvelopeResult`, `ScenaExecutionEnvelope`, `RuntimeBindingContext`, `BindingTrustClass/Action/Assessment` | scena/execution_envelope.py:71-290 | X.8 execution envelope: immutable context (run_id/workspace/posture/security_level/timestamp/parameters/environment, L82-88), deterministic provenance bundle (scena_hash/registry_hash/bound_asset_hashes/envelope_hash, L106-117), replay seal (L126-137) | provenance carrier (see §4.2.7); trust assessment enums L265-290 |
| canonicalisation passes (`StageNormalisationPass`, `TransitionNormalisationPass`, `MetadataNormalisationPass`, `TraceNormalisationPass`, `ErrorNormalisationPass`, `HashingPass`, `SerialisationPass`) + `CanonicalisationEngine`/`CanonicalisationPass`/`NoOpCanonicalisationPass`/`CanonicalisationContext` | scena/canonicalisation/: engine.py:28-70, context.py:22-33, passes/*.py | deterministic pass pipeline ExpandedScena→CanonicalScena | — |
| `ErrorOrigin`, `CanonicalisationError`(+2 subtypes), `ExpansionError` family, `ScenaCompilationError` | scena/errors.py:23-34, scena/canonicalisation/errors.py:47-104, expansion/errors.py | diagnostics | `CanonicalError` (canonical.py:267-278) vs `CanonicalError` TypedDict (runtime_classes.py:159-164) — duplicate name |
| `GovernanceContext` (scena/ingestion.py:37-48) | scena/ingestion.py | scena creation/ingestion context | **name collision** with cognition/engine/contracts.py:60-68 |
| `ScenaExecutionEnvelopeError`, `GovernanceValidationError` (scena) | execution_envelope.py:63-68 | envelope errors | name-collision with effective_builder `GovernanceValidationError` (effective_builder.py:193-201) — different exception hierarchies |

#### 4.2.6 Provider semantics

| Surface | Location | Role |
|---|---|---|
| `ProviderConfigIR` / `ProviderConfigEffectiveIR` | chord/ir/types.py:589-591, 876-878 | authored/effective provider **config value-maps** on ChorusIR (L824) / ScenaIR (L975) / NodeIR.providers (L283) |
| `ProviderRef` | runtime/runtime_classes.py:325-332 | runtime canonical provider identity (name/namespace/metadata) |
| `ProviderRegistryRecordV1` / `ProviderBindingEnvelopeV1` / `ProviderBindingResultV1` / `DefaultProviderBindingV1` | runtime/provider_binding_v1.py:28-59, 100-111 | capability→provider binding (registry record: provider_id/name/version/capabilities/enabled/params); `capability_for_tool_id` L203-207 |
| `ProviderResponse` | runtime/runtime_classes.py:599-609 | provider call result (capability_id/payload/metadata) |
| `ProviderRegistry` (ABC) | chorais/execution/registry.py:125-135 | "Registry is the ONLY coupling point between the ExecutionEngine and the outside world" |
| `ProviderRegistry` (category) | chorais/providers/registry.py:57-67 | runtime registry for provider backends + capabilities; required metadata domains incl. `provenance_contract` |
| `ProviderRegistry` (capabilities/versions) | chorais/providers/version_negotiation.py:205-215 | **third same-named registry** — capabilities/versions/compatibility matrix |
| `RuntimeRegistryHub` / `RuntimeRegistryHubBuilder` | chorais/execution/hub.py:190-200, discovery.py:851-861 | unified registry facade (providers/memory/safety/…) |
| cognition `LLMClient` + provider/* dispatchers | cognition/provider/base.py:17-27 + openai/claude/gemini/ollama/vllm/local/azure | prompt-execution provider clients (cognition engine layer) |
| `LLMProvider` | chorais/natos/natos_envelope_v2.py:49-56 | envelope-level provider+model record |
| `ProviderConfigEffectiveIR` consumers | chord/ir/types.py:877; effective_builder.py | resolution into `dict[str, ValueIR]` |

Verdict for C-Q1 "ProviderIR": provider semantics are **distributed but
stage-coherent** (config-map → identity-ref → capability-binding → response). No
single amendable class covers all four stages, but creating ProviderIR would
collapse distinct lifecycle roles; see §4.5 verdict.

#### 4.2.7 Cognition state & provenance machinery

**Cognition config travel (C-Q1 "CognitionIR" concept):**
1. Authored: `PersonaIR.cognition: dict[str, ValueIR]` (types.py:455), `ClusterIR.cognition` (types.py:473).
2. Resolved: merged into `PersonaEffectiveIR.fields` / `ClusterEffectiveIR.fields` by `EffectiveIRBuilder.build_effective_persona` (effective_builder.py:2188-2192) / `build_effective_cluster` (L2268-2272); `merge_cognition_and_config`.
3. Inheritance: `build_effective_persona_with_inheritance` (inheritance.py:154-164) — `_persona_fields` merges cognition+config (L144-151).
4. Cognition-engine boundary: `cognition/registry/chord_adapter.py` — `_map_fields` (L24-25) flattens ValueIR→primitives; `_persona_model_payload` / `_persona_model_payload_from_ir` (L28-38, 103-113) produce `PersonaModel` payloads; `materialize_persona_ir`/`materialize_cluster_ir` (L179-184).
5. Engine contracts: `PersonaModel` (cognition/engine/contracts.py:19-30: persona_id/version/cognition: Mapping/config: Mapping/weights/behaviour_config), `ClusterModel` (L37-48: cluster_id/version/cognition/config/persona_ids/weights…), loaded by `ClusterDefinition.load_from_dict` (cognition/cluster/model.py:26-70, required keys `cluster_id, version, cognition, config` L37).
6. Runtime persona hydration: `RuntimePersona` (hydration.py:196-292).

**Provenance representation (C-Q1 "ProvenanceIR" concept):**
- Compile-time tag: `ValueIR.provenance: str` field (types.py:76-78) with constants `PROVENANCE_AUTHORED/_DERIVED/_INJECTED` (types.py:69-71). Excluded from equality/repr (comment L63-67). Semantics documented L51-67: authored (default) / derived (lowering composition) / injected (system overlays; never raised, never enveloped at persona exit, never hydrated).
- Helpers: `is_injected` (L183-185), `tag_derived`/`tag_derived_mapping` (L188-201), `strip_injected_values` (L204-212).
- Enforcement at exactly three persona exits: `EffectiveIRBuilder.build_effective_persona` (effective_builder.py:2188), `raise_persona_to_chord` (raising.py:87-109 — strips INJECTED entry-level), `RuntimeHydrationLayer` (hydration.py:628+). Assembly/cluster/scena envelopes receive tags but are ECOS-scoped (types.py:67 comment; raising.py:100-104).
- Tests: `tests/unit/test_persona_provenance_k5.py` (tagging, determinism, enforcement; e.g. L212-319).
- Runtime provenance is a **different concept**: audit-derived chains — `ProvenanceBundle` machinery in runtime/provenance_chain.py:43-591 (`build_provenance_bundle_from_audit` L43-53, `compare_provenance_bundles` L71-81); certified entries `CertificationProvenanceEntry`/`CertificationProvenanceChain`/`ProvenanceEnricher` (runtime/provenance_certification.py:13-164); execution-side `ExecutionProvenance` (scena/execution_envelope.py:106-117) + `EnvelopeSealingMetadata` (L140-151) + `BindingTrustAssessment.provenance_chain/provenance_hash` (L279-290).
- **No `ProvenanceIR` class exists anywhere** (grep: only `PROVENANCE_*` string constants). The existing carrier of value-level provenance is the `provenance` field on `ValueIR`; the existing carrier of runtime provenance is the chain/bundle types above.

### 4.3 Duplication register (exact / near duplicates)

#### 4.3.1 Ruled duplicate pairs (activation-known, verified)

**Pair 1 — `PersonaIR` ×2 — verdict: DISTINCT-SEMANTICS-SAME-NAME**

| Field | `chord/ir/types.py:443-466` (grammar-facing, mutable, slots) | `chord/pipeline_v2/assembly_lowering.py:31-53` (frozen, slots) |
|---|---|---|
| name | `name: str` (L453) | `name: str` (L41) |
| version | `version: str` (L454) | — |
| extends | — | `extends: Optional[str] = None` (L42) |
| metadata | — | `metadata: Dict[str, Any]` (L43) |
| injected_keys | — | `injected_keys: Set[str]` (L44, H.2 injected-default tracking) |
| cognition | `cognition: dict[str, ValueIR]` (L455) | — |
| config | `config: dict[str, ValueIR]` (L456) | — |
| profile | `profile: str \| None` (L457) | — |
| profile_refs | `profile_refs: list[str]` (L458) | — |
| identity/governance/compatibility | dict[str, ValueIR] (L459-461) | — |
| inheritance/visibility/imports/overrides/capabilities | dict[str, ValueIR] (L462-466) | — |
| mutability | mutable dataclass | `frozen=True`; `to_dict()` L46-53 |

Only shared field: `name`. The pipeline_v2 twin is an H.1-era "normalized persona
metadata" record (whitelist metadata keys + injected-key tracking); the types.py
twin is the Batch K seven-surface authored IR whose docstring (L445-452) explicitly
states "There is deliberately no `uses` field". **Classification:
distinct-semantics-same-name** (worst class: not even overlapping field sets). The
`extends`/`injected_keys` semantics of the twin have no home in types.py PersonaIR —
but per C-Q1 they map to PersonaIR inheritance/overrides surfaces, not to a new type.

**Pair 2 — `AssemblyIR` ×2 — verdict: DISTINCT-SEMANTICS-SAME-NAME**

| Field | `chord/ir/types.py:414-440` (authored grammar IR) | `chord/pipeline_v2/assembly_lowering.py:84-102` (frozen) |
|---|---|---|
| name | `name: str` (L416) | `name: str` (L87) |
| version | `version: str` (L417) | `version: str` (L88) |
| description | `description: str \| None` (L418) | — |
| inputs/outputs | `dict[str, ValueIR]` (L419-420) | — |
| uses | `uses: list[UseIR]` (L421) | — |
| graph | `graph: GraphIR` (L422) | — |
| nodes | `nodes: dict[str, NodeIR]` (L423) | — |
| overrides | `overrides: list[OverrideIR]` (L424) | — |
| hooks/signals | dict/list (L425-426) | — |
| memory/metadata | `dict[str, ValueIR]` (L427-428) | — |
| profile/profile_refs/identity/governance/compatibility | L429-433 | — |
| extends/origins | L434-435 | — |
| merge_report/conflicts/inheritance_traces | H.3.3 fields (L437-440) | — |
| personas | — | `personas: Dict[str, PersonaIR]` (L89) — the *lowered* persona record dict |
| scenas | — | `scenas: Dict[str, ScenaIRWithPersonaMetadata]` (L90) |
| defaults_applied | — | `defaults_applied: Dict[str, Any]` (L92) |

Shared fields: `name`, `version` only. The pipeline_v2 twin is a lowering-pipeline
bundle (personas+scenas+defaults), not an assembly IR. **Classification:
distinct-semantics-same-name.**

#### 4.3.2 Additional same-name duplicates found by scan

| Pair | Locations | Diff | Classification |
|---|---|---|---|
| `NatosEnvelopeType` | chorais/natos/natos_envelope.py:36-99 (~40 members) vs chorais/natos/natos_envelope_v2.py:32-43 (10 members) | v2 re-declares the enum with a divergent subset + new members (governance.report, abyss.store/get/list) | **overlapping** — same concept, divergent member sets; importing either silently changes validation |
| `GovernanceContext` | cognition/engine/contracts.py:60-68 (`profile_id, policy_version, rights`) vs scena/ingestion.py:37-48 (`register_scena, attach_diagnostic, source_type, source_id, source_uri, trust_level, posture, allow_scena_creation`) | entirely different fields | **distinct-semantics-same-name** |
| `ExecutionContext` | cognition/engine/contracts.py:76-87 (`execution_id, request_id, input_payload, user_intent, risk_level, cluster_type`) vs scena/execution_envelope.py:71-92 (`run_id, workspace_id, posture, security_level, timestamp, parameters, environment`) | different lifecycles (cognition engine vs scena run) | **distinct-semantics-same-name** |
| `CanonicalError` | scena/canonical.py:267-289 (dataclass: severity/code/message/origin: CanonicalErrorOrigin/metadata) vs runtime/runtime_classes.py:159-164 (TypedDict: severity/code/message/origin/metadata) | same 5-field concept, different type system (dataclass vs TypedDict) | **overlapping** |
| `GovernanceValidationError` | chord/ir/effective_builder.py:193-201 vs scena/execution_envelope.py:67-68 | two unrelated exception types (structured diagnostics vs envelope error) | **overlapping (name only)** |
| `TransitionIR` ≡ `RuntimeTransition` | chord/ir/types.py:679-685 (`kind, target_stage, predicate, source_order, origin`) vs runtime/hydration.py:358-369 (`kind, target_stage, predicate, source_order, origin`) | **field-identical re-declaration** (hydration mirror) | **identical (re-declared)** — import would suffice |
| `InvocationIR` family vs `InvocationIRv2` etc. | types.py:663-676 vs pipeline_v2/types.py:57-61 | V2 drops `dsl_name`, `seq`, `logical_tick` | **overlapping (projection)** |
| `StageIR` vs `StageIRv2` | types.py:739-776 vs pipeline_v2/types.py:72-79 | V2 = frozen tuple projection, drops G.2/G.3/G.5/J.x/dependency/replay metadata | **overlapping (projection)** |
| `ScenaIR` vs `ScenaIRv2` | types.py:966-1005 vs pipeline_v2/types.py:82-94 | V2 drops resources/providers/memory/safety/ingress/allow/deny/registry/raises metadata; adds run_target + V2 metadata bundle | **overlapping (projection)** |
| `ScenaEffectiveIR` vs `EffectiveScenaIRv2` | types.py:931-963 vs pipeline_v2/types.py:123-136 | V2 = primitive projection | **overlapping (projection)** |
| `EffectiveStageIRv2` ≡ `StageIRv2` (fields), `EffectiveInvocationIRv2` ≡ `InvocationIRv2`, `EffectiveTransitionIRv2` ≡ `TransitionIRv2` | pipeline_v2/types.py:97-120 vs 56-79 | field-identical within the same file (effective = base copy) | **identical (intra-file)** |
| `PersonaModel` (cognition/engine/contracts.py:19-30) vs `PersonaIR` | cognition vs chord | Model is the engine-side contract (persona_id/cognition/config/weights/behaviour_config) populated from PersonaIR/PersonaEffectiveIR via chord_adapter | **overlapping, intentional boundary** — not a defect, but the typing seam (`Mapping[str, Any]`) is where ValueIR typing is lost |
| `ProviderRegistry` ×3 | chorais/execution/registry.py:125, chorais/providers/registry.py:57, chorais/providers/version_negotiation.py:205 | three provider registries with different roles (ABC coupling point / backend registry / capability+version registry) | **overlapping (same name, three roles)** |
| `NatosEnvelopeType` member drift | (above) | — | covered |

No other duplicate dataclass names were found across `pipeline_v2` vs `chord/ir` or
`cognition` vs `chorais` beyond those listed (scan:
`^class (PersonaIR|AssemblyIR|ScenaIR|StageIR|InvocationIR|TransitionIR|ClusterIR|PredicateIR)\b`
over the authoritative tree).

### 4.4 Overlap register (different-name-same-concept)

| # | Concept | Surfaces |
|---|---|---|
| O1 | **"ProviderIR" concept** | `ProviderConfigIR`/`ProviderConfigEffectiveIR` (types.py:589-591, 876-878) + `NodeIR.providers` (types.py:283) + `ProviderRef` (runtime_classes.py:325-332) + `ProviderRegistryRecordV1`/`ProviderBindingEnvelopeV1` (provider_binding_v1.py:28-49) + `ProviderResponse` (runtime_classes.py:599-609) + `LLMProvider` (natos_envelope_v2.py:49-56) + cognition `LLMClient` dispatchers (cognition/provider/base.py:17-27). No single carrier; semantics split config-map / identity / binding / response. |
| O2 | **"RuntimeIR" concept** | `StageIR`/`InvocationIR`/`TransitionIR` (types.py) → `CanonicalScena`/`CanonicalStage`/`CanonicalTransition` (scena/canonical.py:303-394) → `PredicateIR`/`ExecutableTransition`/`ExecutablePlan` (executable_plan.py:24-56) → `RuntimeScena`/`RuntimeStage`/`RuntimeTransition` (hydration.py:400-432) → `RuntimeLoopV2Request/Result` (runtime_loop_v2.py:77-98) → `ExecutionPlan` (scena/compiled.py:247-258). Predicate string carries three vocabularies (see O7). |
| O3 | **"ProvenanceIR" concept** | value-tag: `ValueIR.provenance` (types.py:76-78); runtime chains: `ProvenanceBundle` family (provenance_chain.py); certified chains (provenance_certification.py:13-94); execution provenance (execution_envelope.py:106-151); envelope fragment kind `"provenance"` (natos_envelope.py:120); `HydrationLogEntry.provenance` (hydration.py:154-165). |
| O4 | **"CognitionIR" concept** | `cognition: dict[str, ValueIR]` on `PersonaIR` (types.py:455) / `ClusterIR` (types.py:473); merged into `PersonaEffectiveIR.fields` (types.py:491); flattened by `chord_adapter._map_fields` (chord_adapter.py:24-25) into `PersonaModel.cognition: Mapping[str, Any]` (engine/contracts.py:24). |
| O5 | **"EffectiveIR" umbrella** | `PersonaEffectiveIR`, `ClusterEffectiveIR`, `ChorusEffectiveIR`, `ScenaEffectiveIR` (suffix) vs `EffectiveAssemblyIR` (prefix, types.py:536) vs `EffectiveScenaIRv2` family (pipeline_v2) — same concept, three naming conventions, plus 11 field-identical `*EffectiveIR` wrappers (types.py:865-920). |
| O6 | **Stage lifecycle** | `StageAST` → `ExpandedStage` → `CanonicalStage` → `ExecutionStage` → `StageIR` (authored) → `EffectiveAssemblyIR.nodes`/`ScenaEffectiveIR.stages` → `StageIRv2`/`EffectiveStageIRv2`/`SemanticStageV2` → `RuntimeStage` → `ExecutableStage` — 9 representations of "stage". |
| O7 | **Predicate vocabulary** | `TransitionIR.kind`: goto/when/on_error (types.py:681) · `CanonicalTransition.type`: default/conditional/error/always (scena/canonical.py:353) · `PredicateIR.kind`: always/conditional/error/never (executable_plan.py:21-28). |
| O8 | **Metadata surfaces** | `MetadataIR` (types.py:609-611) · `MetadataV2` (pipeline_v2/types.py:47-53) · `MetadataAST` (scena/ast.py:135-145) · `ExpandedMetadata` (expanded.py:39-50) · `CanonicalMetadata` (canonical.py:171-182) · `ExecutionMetadata` (compiled.py:79-90) · `StageGovernanceIR` (types.py:710-712). |
| O9 | **Envelope concept** | `NatosEnvelope`/`NatosEnvelopeV2` (natos), `ExecutionEnvelope` (runtime/envelope.py:79), `ScenaExecutionEnvelope` (scena/execution_envelope.py:188), `GovernanceEnvelopeIR` (types.py:375-411), `ProviderBindingEnvelopeV1` — "envelope" names 5 different things. |
| O10 | **Uses/dependency refs** | `UseIR` (persona/cluster/assembly, types.py:231-236) · `NameVersionRef` (types.py:215-228) · `DependencyIR` (scena/chorus, types.py:779-813) · `ExpansionDependencyIR` (types.py:309-314) · `AssemblyRefIR` (types.py:575-581) · `ParsedReference` (cognition/registry/resolve.py:24-29). |
| O11 | **Error-envelope concept** | `ErrorEnvelopeV2` (pipeline_v2/types.py:6-13) · `CanonicalError` ×2 (scena/canonical.py:267, runtime_classes.py:159) · `ConsistencyIssue`/`IRValidationIssue`/`GovernanceDiagnostic`/`InterpolationValidationError`/`SemanticDiagnosticV2` — diagnostic shapes proliferate. |

### 4.5 Gap analysis (C-Q1 gate)

#### 4.5.1 `CognitionIR`
- **Existing carriers:** `PersonaIR.cognition` / `ClusterIR.cognition` (`dict[str, ValueIR]`, types.py:455/473) → `PersonaEffectiveIR.fields`/`ClusterEffectiveIR.fields` (types.py:491/521) → `PersonaModel.cognition`/`ClusterModel.cognition` (engine/contracts.py:24/43, `Mapping[str, Any]`) via `cognition/registry/chord_adapter.py:24-129`; engine-side loading via `cognition/cluster/model.py:26-70`.
- **Amendable?** Yes. The charter semantics (typed cognition configuration traveling authored→effective→engine) are already carried end-to-end by the `dict[str, ValueIR]` surface with provenance tags. The only weak point is the `Mapping[str, Any]` typing loss at the engine boundary — amendable by tightening `PersonaModel`/`ClusterModel` typing or a chord_adapter contract, not by a new IR class.
- **Real gap?** No proven gap. No evidence of cognition semantics that cannot live on the existing surfaces.
- **Verdict: MAP-AND-EXTEND** — carriers: `PersonaIR.cognition` / `ClusterIR.cognition` + `PersonaModel`/`ClusterModel` at the engine boundary. Do NOT create CognitionIR.

#### 4.5.2 `RuntimeIR`
- **Existing carriers:** compile-time `StageIR`/`InvocationIR`/`TransitionIR` (types.py); semantic normal form `CanonicalScena` family (scena/canonical.py:303-394, explicitly "the semantic normal form"); runtime plan `PredicateIR`/`ExecutableTransition`/`ExecutablePlan` (executable_plan.py:24-56); hydrated `RuntimeScena` family (hydration.py:400-498); loop contract `RuntimeLoopV2Request/Result` (runtime_loop_v2.py:77-98); compiled `ExecutionPlan` (scena/compiled.py:247-258).
- **Amendable?** Yes. Each lifecycle stage already has a governed, deterministic carrier; the hop contracts are codified (ExecutablePlanBuilder validates CanonicalScena invariants, executable_plan.py:205-215).
- **Real gap?** No proven gap. The gap-feeling comes from *multiplicity* (9 stage representations, O6) and *predicate vocabulary drift* (O7) — both are unification problems, not missing-carrier problems. A new RuntimeIR would add a 10th.
- **Verdict: MAP-AND-EXTEND** — carriers: `CanonicalScena` (semantic) + `PredicateIR`/`ExecutablePlan` (runtime). Do NOT create RuntimeIR.

#### 4.5.3 `ProviderIR`
- **Existing carriers:** config `ProviderConfigIR`/`ProviderConfigEffectiveIR` (types.py:589-591/876-878); identity `ProviderRef` (runtime_classes.py:325-332); capability binding `ProviderRegistryRecordV1` + `ProviderBindingEnvelopeV1` + `DefaultProviderBindingV1` (provider_binding_v1.py:28-111); response `ProviderResponse` (runtime_classes.py:599-609); registries `RuntimeRegistryHub` (execution/hub.py:190), `ProviderRegistry` ×3 (execution/registry.py:125, providers/registry.py:57, providers/version_negotiation.py:205); envelope record `LLMProvider` (natos_envelope_v2.py:49-56).
- **Amendable?** Yes — closest single candidate: `ProviderRegistryRecordV1` already carries provider_id/name/version/capabilities/enabled/parameters (provider_binding_v1.py:28-35). If M.2 wants one provider descriptor, extend this (or add identity fields to `ProviderConfigIR`) rather than minting ProviderIR.
- **Real gap?** Arguable *scattering* (O1), but each stage's surface is load-bearing (config resolution, binding, response). Conservative C-Q1 reading: no proven gap that "no existing IR class can be amended to cover" — binding authority exists.
- **Verdict: MAP-AND-EXTEND** — carriers: `ProviderConfigIR` (config) + `ProviderRegistryRecordV1`/`ProviderBindingEnvelopeV1` (binding) + `ProviderRef` (identity). Do NOT create ProviderIR. If provider versioning/identity must enter IR, amend `ProviderConfigIR` (hydration.py:119-129 already notes the provider-versioning seam).

#### 4.5.4 `ProvenanceIR`
- **Existing carriers:** value-level tag `ValueIR.provenance` + `PROVENANCE_*` constants + helpers (types.py:69-212); enforcement exits (effective_builder.py:2188, raising.py:87-109, hydration.py RuntimeHydrationLayer:628); runtime audit chains `ProvenanceBundle`/`IdentityChain`/`GovernanceDecisionChain`/… (provenance_chain.py:43-591); certified `CertificationProvenanceChain` (provenance_certification.py:13-94); execution `ExecutionProvenance`/`EnvelopeSealingMetadata` (execution_envelope.py:106-151); `BindingTrustAssessment.provenance_chain` (execution_envelope.py:279-290).
- **Amendable?** Yes for the value domain: make `ValueIR.provenance` a `Literal` (types.py:76-78). Runtime chains already have dedicated governed types.
- **Real gap?** No. "Provenance" names two different domains (value-tag vs audit-chain); forcing one ProvenanceIR would conflate them — the opposite of the C-Q1 intent.
- **Verdict: MAP-AND-EXTEND** — carriers: `ValueIR.provenance` field (compile-time) + `ProvenanceBundle`/`CertificationProvenanceChain`/`ExecutionProvenance` (runtime). Do NOT create ProvenanceIR.

**C-Q1 summary: 0 of 4 conceptual names are GAP-JUSTIFIED. All four MAP-AND-EXTEND.**

### 4.6 Round-trip surfaces

#### 4.6.1 `tests/test_roundtrip_g2b.py`
- Contract: Chord → AST → IR → Chord → AST → IR; verify semantic equivalence each layer (docstring L1-7). Pipeline: `parse_chord_file` → `IRBuilder.build_file_ir` → `raise_chord_file` → re-parse → re-lower → compare (L20-124).
- Checks: scena count, stage count, invocation count, transition count, `implicit_next`, `original_transitions_count`, `implicit_entry` (L48-106).
- Corpus: 10 chorus fixtures (`tests/fixtures/chorus/*.chord`, L129-140); pytest-parametrized L199-202.
- Covers **scenas only** (no personas/clusters/assemblies/choruses identity checks).

#### 4.6.2 `tests/test_roundtrip_validation_g26.py`
- Full corpus: every `tests/**/*.chord` (L187-194). Adds checks: `entry_stage`, `implicit_entry`, `block_presence` (G.2-C), `implicit_when_true`/`implicit_error_fallback`/`implicit_self_loop`, `source_order` (L82-109).
- **Current state of the L-Q1 residual (verified against Batch-L log):** §7.9.3 (HITL-3-BATCH-L-SESSION-LOG.md:431-472): roundtrip g26 identity was fixed (part 1) and the residual — `test_roundtrip[…test_inheritance.chord]` stage-key asymmetry `escalate__1` vs `escalate__2`, caused by raising emitting merged (inherited) stages inside the `extends` header (raising.py:276-279), so re-parse assigns fresh source_order — was ruled L-Q1 option (a): one-shot retrofit of `chord/ir/raising.py`. §7.10.1 (same file:525-528): "identity modernization + L-Q1 raising fix confirmed suite-validated… zero regressions from either". Batch-L closure (§9, L1401-1409): full-suite 0 failed. Batch-M session log §8.5 records the residual as "pending — verify status during M.0": per the L6 closure evidence, the g26 failure is resolved as of the L6 baseline (`tests/results/HITL-3/Batch-L/testsuite-L6.json` — 17435 passed / 0 failed). No post-L6 regression evidence found; status: **resolved at L6 baseline; no new failure observed**.
- **Latent residual (recorded, still open):** assembly raising gap — "raised output lacks `assembly BaseAssembly@1.0` / `ChildAssembly@1.0` (g26 compares scenas only, so this is latent)" (Batch-L log L468-472). Assembly round-trip is not a test surface today.
- Also latent per §7.9.3: uses/overrides raising asymmetries noted in the same record (assemblies entirely absent from raised output).

#### 4.6.3 Golden surfaces
- `tests/test_golden_ingestion.py` (L59-84): 7 fixtures — simple, multi_stage, transitions, invocations, governance, expansions, host_style; asserts `chord_to_scena(source).to_dict()` == `tests/golden/<fixture>/canonical_scena.json` (sorted JSON), reproducibility across two runs, and a nondeterminism scan (UUID regex + forbidden keys `created_at/updated_at/request_id/execution_id`, L31-56).
- `tests/golden/invocations/canonical_scena.json` exists; its content includes canonical **errors** — `SCENA_METADATA_SCHEMA_NOT_FOUND` for `scena.metadata`, `stages.End.metadata`, `stages.Work.metadata`, `transitions.Work->End.metadata` (severity "error"; lines 1-40 shown). I.e., the golden captures the current governed behavior where metadata blocks fail schema lookup — a behavioral snapshot worth re-checking when M.1 touches the metadata grammar.
- **`tests/test_golden_runtime.py`: EXISTS** (errata E1 — draft C's initial NOT-FOUND claim was a path-glob artifact; `find_path` glob `**/tests/test_golden*.py` confirms live-tree files `tests/test_golden_errors.py`, `tests/test_golden_ingestion.py`, `tests/test_golden_runtime.py`). Coverage role not inventoried in depth (U5) — fold into the M.1/M.6 grammar-contract-test inventory.
- No `tests/golden/**` fixture beyond the 7 canonical_scena.json files was found. Runtime-side goldens live in `tests/replay_golden/` (replay scenarios) and `tests/verification/test_providers_golden.py`.

### 4.7 Misaligned naming register

| # | Misalignment | Evidence |
|---|---|---|
| N1 | `PersonaIR` name means two things; only the types.py one is grammar-facing; pipeline_v2 one has no `version`, no `cognition` | types.py:443-466 vs assembly_lowering.py:31-53 (§4.3.1) |
| N2 | `AssemblyIR` likewise | types.py:414-440 vs assembly_lowering.py:84-102 (§4.3.1) |
| N3 | EffectiveIR prefix/suffix split: `EffectiveAssemblyIR` (prefix) vs `PersonaEffectiveIR`/`ClusterEffectiveIR`/`ScenaEffectiveIR`/`ChorusEffectiveIR` (suffix); pipeline_v2 uses prefix again (`EffectiveScenaIRv2`) | types.py:536 vs 487/517/931/838; pipeline_v2/types.py:123 |
| N4 | Effective twin naming drops "Config" inconsistently: `SafetyConfigIR → SafetyEffectiveIR` (Config dropped) but `ProviderConfigIR → ProviderConfigEffectiveIR`, `MemoryConfigIR → MemoryConfigEffectiveIR` (kept) | types.py:599/886 vs 589/876, 594/881 |
| N5 | `NatosEnvelopeType` declared in two modules with different member sets | natos_envelope.py:36 vs natos_envelope_v2.py:32 |
| N6 | `CanonicalError` = dataclass (scena) and TypedDict (runtime) | scena/canonical.py:267 vs runtime_classes.py:159 |
| N7 | `GovernanceContext` / `ExecutionContext` reused across cognition-engine and scena domains with unrelated fields | engine/contracts.py:60/76 vs scena/ingestion.py:37 / execution_envelope.py:71 |
| N8 | Three predicate vocabularies for the same transition predicate concept | types.py:681 / canonical.py:353 / executable_plan.py:21 (O7) |
| N9 | `ScenaIRWithPersonaMetadata` embeds "ScenaIR" in its name but is a metadata carrier (stages typed `Dict[str, Any]`) | assembly_lowering.py:56-81 |
| N10 | `PipeCallIR` alias + `InterpolationIR.pipes` property vs `FilterCallIR`/`filters` — dual DSL-era naming retained for compat | types.py:129, 157-162 |
| N11 | `InvocationIR.dsl_name` vs `target` (documented dual identity, J.3) | types.py:669-673 |
| N12 | `RuntimeTransition` re-declares `TransitionIR` field-for-field instead of importing | hydration.py:358-369 vs types.py:679-685 |
| N13 | `ProviderRegistry` name used by three unrelated registry classes | execution/registry.py:125 / providers/registry.py:57 / providers/version_negotiation.py:205 |
| N14 | `StageIR.id`+`name` vs `CanonicalStage.id` (canonical stable) vs `ExpandedStage.name` only vs `ExecutableStage.stage_id` vs `RuntimeStage.id` — stage identity key naming drifts per layer | types.py:740-742 / canonical.py:303-314 / expanded.py:99-110 / runtime_classes.py:402-413 / hydration.py:378-389 |
| N15 | types.py `PersonaIR`/`ClusterIR` docstring says config "MUST NOT carry extracted keys" while raising re-extracts into config (Addendum 7 §2) — naming of "config" as both authored surface and extraction home is load-bearing but undocumented in the class name | types.py:445-452 + raising.py:100-104 |

### 4.8 Required unification / refactor recommendations for M.2 (ranked)

| # | Action | Target files | Risk | ADR? |
|---|---|---|---|---|
| **R1 (P0)** | Eliminate the two shadow IR names: rename pipeline_v2 `PersonaIR` → e.g. `PersonaResolutionRecord` and `AssemblyIR` → e.g. `AssemblyLoweringBundle` (H.1 lowering artifacts, not grammar IR). Do not merge their fields into types.py classes (distinct semantics — merging would violate M-R3 in the other direction). Optionally have lowering consume `types.PersonaIR` where the 7-surface data is actually needed. | chord/pipeline_v2/assembly_lowering.py (+ callers in chord/pipeline_v2/*.py, tests referencing H.1 lowering) | Medium — H.1 pipeline + test fixtures; name-only change keeps behavior | **Yes** (naming/semantics ruling, M-R3 alignment) |
| **R2 (P0)** | De-duplicate the V2 stage family: make `InvocationIRv2/TransitionIRv2/StageIRv2/ScenaIRv2/EffectiveScenaIRv2` projections derived from the authoritative types.py classes (or a single source-of-truth definition), preserving the frozen/tuple envelope contract; collapse `Effective*IRv2` ≡ base V2 identity copies. Must re-baseline `scena_evaluator_envelope`/`evaluator_runtime_envelope` hashes. | chord/pipeline_v2/types.py, lowering.py, projection.py, semantic_projection.py, handoff.py, pipeline.py, __init__.py | Medium — golden/envelope hash churn, public API (pipeline_v2 exports) | **Yes** (V2 schema freeze ruling) |
| **R3 (P1)** | Single-source `NatosEnvelopeType` (v2 imports from v1, or version-scoped enums renamed `NatosEnvelopeTypeV2`). | chorais/natos/natos_envelope_v2.py, natos_envelope.py, callers | Low | No |
| **R4 (P1)** | EffectiveIR naming convention ruling: adopt suffix `XEffectiveIR`; rename `EffectiveAssemblyIR` → `AssemblyEffectiveIR` (and decide `EffectiveScenaIRv2` → `ScenaEffectiveIRV2` at R2 time). | chord/ir/types.py, effective_builder.py, normalizer.py, pipeline_v2, callers/tests | Medium (rename ripple across builder/callers) | **Yes** (naming ruling for the whole Effective family) |
| **R5 (P1)** | Disambiguate cross-package name collisions: `GovernanceContext` (cognition vs scena/ingestion) and `ExecutionContext` (cognition vs scena/execution_envelope) — rename one side (suggest keeping cognition-engine names, renaming scena side to `ScenaIngestionContext` / `ScenaExecutionContext`). | cognition/engine/contracts.py, scena/ingestion.py, scena/execution_envelope.py + callers | Low-medium | No (record in domain model) |
| **R6 (P1)** | Predicate-vocabulary unification (O7): single documented mapping goto/when/on_error ↔ default/conditional/error/always ↔ always/conditional/error/never; consider deriving `PredicateIR.kind` from `CanonicalTransition.type` via one named function (already `_normalise_predicate`, executable_plan.py:130-139) and codify the vocabulary in the grammar contract tests (M.1/M.6). | chord/ir/types.py (doc), scena/canonical.py, runtime/executable_plan.py, tests | Medium — round-trip identity depends on exact vocab | **Yes** |
| **R7 (P2)** | Import `TransitionIR` in hydration.py instead of re-declaring `RuntimeTransition` (field-identical), or record an explicit freeze reason. | chorais/runtime/hydration.py | Low (serialization unchanged) | No |
| **R8 (P2)** | Converge `CanonicalError`: make runtime TypedDict mirror the scena dataclass (or rename runtime one `RuntimeCanonicalError`). | runtime/runtime_classes.py, scena/canonical.py | Low | No |
| **R9 (P2)** | Provider semantics: amend `ProviderRegistryRecordV1` (or `ProviderConfigIR`) as the single provider-descriptor authority per C-Q1 map-and-extend; deduplicate the three `ProviderRegistry` classes or rename the version-negotiation one (`ProviderCapabilityRegistry`). | runtime/provider_binding_v1.py, chord/ir/types.py, chorais/providers/registry.py, version_negotiation.py, execution/registry.py | Medium (registry refactor) | **Yes** if fields are added |
| **R10 (P3)** | Retire `PipeCallIR` alias + `InterpolationIR.pipes` setter once callers migrate; add `Literal` typing to `ValueIR.provenance`; consider assembly-raising residual (raise `assembly X@v` declarations) as the follow-up to the L-Q1 latent gap. | chord/ir/types.py, raising.py, callers | Low-medium; raising change touches round-trip identity | No (raising change → note in session log like L-Q1) |

### 4.9 Top IR findings for M.2 (priority-ordered)

1. **`PersonaIR` duplicate is distinct-semantics-same-name** — pipeline_v2 twin (assembly_lowering.py:31-53) is an H.1 metadata record; types.py:443-466 is the Batch K seven-surface grammar IR. Rename required (M-R3); do not merge.
2. **`AssemblyIR` duplicate, same verdict** — types.py:414-440 (23-field authored IR) vs assembly_lowering.py:84-102 (5-field lowering container). Shared fields: name/version only.
3. **The entire V2 shadow family** (19 dataclasses, pipeline_v2/types.py) projects the authoritative stage/invocation/transition/scena shapes with fidelity loss (drops `dsl_name`, `seq`, `logical_tick`, G.2/G.3/J.x metadata) and intra-file Effective≡base copies — the largest unification surface in M.2.
4. **`NatosEnvelopeType` declared twice with divergent member sets** (natos_envelope.py:36 vs natos_envelope_v2.py:32) — silent validation divergence risk.
5. **Cross-package name collisions:** `GovernanceContext` and `ExecutionContext` each defined twice with unrelated fields (cognition/engine/contracts.py vs scena/ingestion.py / execution_envelope.py); `CanonicalError` twice (dataclass vs TypedDict).
6. **C-Q1: all four conceptual names MAP-AND-EXTEND** — CognitionIR→`PersonaIR.cognition`+`PersonaModel`; RuntimeIR→`CanonicalScena`+`PredicateIR`/`ExecutablePlan`; ProviderIR→`ProviderConfigIR`+`ProviderRegistryRecordV1`; ProvenanceIR→`ValueIR.provenance`+`ProvenanceBundle`. Zero gap-justified cases.
7. **Provenance is a field, not an entity** — one `str` field on `ValueIR` (types.py:76-78) with three enforcement exits; weakly typed (`str`, not `Literal`); runtime provenance is a separate governed chain domain (provenance_chain.py) — keep the domains distinct.
8. **Nine stage representations across the lifecycle** (StageAST→ExpandedStage→CanonicalStage→ExecutionStage→StageIR→StageIRv2/Effective/Semantic→RuntimeStage→ExecutableStage) with drifting identity-key naming (`id`/`name`/`stage_id`); predicate vocabulary drift ×3.
9. **Round-trip status:** g26 residual (L-Q1, raising.py stage-key asymmetry) resolved and suite-validated at L6 baseline (17435 passed / 0 failed); **latent** assembly-raising gap remains (assemblies absent from raised output; g26 compares scenas only). Golden ingestion covers 7 fixtures incl. `invocations`, whose golden bakes in `SCENA_METADATA_SCHEMA_NOT_FOUND` errors. `tests/test_golden_runtime.py` exists (errata E1; coverage role U5).
10. **Provider semantics scattered across ≥7 surfaces** (config-map → identity-ref → capability-binding → response → envelope record → 3 registries) with `ProviderRegistry` reused as a name by three classes — the seam to govern in M.2 R9 rather than a new ProviderIR.

---

## 5. Errata & Corrections Register

| # | Item | Correction |
|---|---|---|
| E1 | Draft C §5.2 claimed `tests/test_golden_runtime.py` is **NOT FOUND** | **Refuted.** `find_path` glob `**/tests/test_golden*.py` confirms live-tree files `tests/test_golden_errors.py`, `tests/test_golden_ingestion.py`, `tests/test_golden_runtime.py`. The draft's negative claim came from a glob that silently matched nothing. Corrected finding: **the file exists**; its coverage role is not inventoried in depth (UNKNOWN detail — fold into M.1/M.6 contract-test inventory) |
| E2 | Directive (and session log §8.3) state "44 cognition/ subpackages" | Live tree has **43** subpackages + `cognition/execution_integration.py` (draft A finding, verified by listing) |
| E3 | Draft B working notes said "≥17 mapKey exclusions" | Exact token-by-token count is **16** (13 word tokens + `true`/`false`/`null` literals); self-corrected inside draft B §4.2 Table B |
| E4 | Draft C §5 has two subsections numbered "5.2" | Cosmetic numbering defect in the draft only; content unaffected |
| E5 | Charter/`session-log §8.1` referenced a second chorus-graph `Cluster ::= "{" { "requires" StringLiteral } "}"` EBNF fragment | **No such rule exists** in `spec/chord.ebnf` or its git history (`git log --all -S 'Cluster ::='` empty). The structurally identical live fragment is `PersonaCapabilitiesBody` (ebnf:302-303 ≡ g4:284-286, EBNF ≡ G4 exactly). Baseline register corrected in §8 update (ratification item R-5) |

## 6. Unknowns Register (not blocking M.1)

| # | Unknown | Where it matters |
|---|---|---|
| U1 | `latest` implicit G4 literal (g4:1073) — likely reserved in name positions; unverifiable without an ANTLR run | M.1 lexer check (reconciliation step 4 validation) |
| U2 | `filter_evaluator.py` / `filter_registry.py` / `pipe_registry.py` internals | M.2 IR unification detail |
| U3 | CEIT-2.7.0 / 2.8.5.4 / 2.8.10 code locations (reports exist; module homes UNKNOWN) | M.3 cognition integration mapping |
| U4 | Fixture/golden usage of `@`-version graph edges and non-map `identity:` values | M.1 reconciliation steps 8-9 surveys |
| U5 | `tests/test_golden_runtime.py` coverage role (exists; content not inventoried) | M.1/M.6 contract-test inventory |
| U6 | Whether `cognition/analysis/placeholder_gap_detector.py` findings are surfaced in CI | M.2 doc/tooling pass |
| U7 | Runtime-side provider-surface itemization (cognition side verified; chorais-side provider layers not itemized) | M.3 provider-stack unification |

## 7. Evidence Checklist Mapping (directive §"Evidence-Collection Checklist")

| Directive evidence category | Satisfied in |
|---|---|
| 1. Cognition Engine — CEIT branches, design docs, subpackages, NATOS v2 envelopes, pipeline entrypoints, CLI flows, mocked-vs-real, missing/partial, duplicated semantics | §2.2 (Template A), §2.4 (Template B), §2.5 (Template E), §2.6 (mocked/stubbed/missing register), §2.7 (duplication risks), §2.8 (test coverage); git facts in §2.2.1 |
| 2. Grammar — full EBNF, full G4, inline fixtures, keyword tables, precedence rules, envelope grammar fragments, parser-regeneration scripts, drift vectors | §3.1-§3.3 (Template C + methodology), §3.4 (precedence), §3.5 (keyword tables), §3.6 (NATOS verdict), §3.7 (H/K/L), §3.2 (tooling), §1 (hashes) |
| 3. IR — all `chord/ir/types.py` classes, `pipeline_v2`, envelope IR surfaces, runtime/provenance/provider semantics, duplicated + conceptual IR | §4.1-§4.2 (Template D), §4.3 (duplication), §4.4 (overlap), §4.5 (C-Q1), §4.6 (round-trip), §4.2 (NATOS transport-classification note) |
| 4. Grounding — referenced artefacts, inconsistencies, gaps, duplication vectors, drift vectors | Throughout; consolidated register in session log §8 (M.0.D) |

## 8. Halt-Clause Status & Ratification Items

### 8.1 Halt clause (M-S6): **NONE TRIGGERED**

No contradiction between charter text and observed implementation blocked the
analysis phase. Two charter-text discrepancies were surfaced as findings rather than
halts (they affect scope wording, not executability): the 44-vs-43 subpackage count
(E2) and the non-existent `Cluster ::= requires` fragment (E5). Both are recorded
with evidence and folded into the ratification list.

### 8.2 Ratification items for tech lead (no halt; recorded per M-S6)

| # | Item | Evidence | Needed decision |
|---|---|---|---|
| R-1 | `identityField` Map↔value divergence **inside the frozen persona baseline** | ebnf:167 vs g4:86-88 (§3.3) | Align EBNF→G4 (`Map`→`value`) or G4→EBNF; requires sign-off per C-Q3/K Addendum (M.1 step 8) |
| R-2 | CEIT vs CIET naming divergence for the same cognition-engine lineage | ledger.json (CEIT) vs `conversation_history/CIET-2.9*`, `CIET-2.10` | Canonicalize naming in the glossary/domain model |
| R-3 | Stale spec status lines: 5 × "CCE is not yet implemented" (`docs/design/chorais/cognition-engine-{api,folder-structure,integration,mvp-plan,persona-cognition-engine}.md`) + `execution-layer-enforcement-contract.md` header `Status: DESIGN` vs implemented code; 14 stale skeleton docstrings in cognition modules | §2.2.3, §2.7 | Authorize a documentation-truth pass (M.2 doc pass) |
| R-4 | "Envelope grammar" (M-R1 surface) has **no grammar artefact** to reconcile | §3.6 | Confirm whether envelope grammar work in M.1 is new-surface creation (needs M-R3 gap justification) or is deferred/renamed |
| R-5 | Non-existent `Cluster ::= "{" { "requires" StringLiteral } "}"` baseline fragment | E5 (§5) | Confirm the baseline record correction (cluster grammar = cluster decls + chorus-graph/envelope fragments per C-Q2) |
| R-6 | Ledger gaps: CEIT-2.7.0/2.7.1/2.8.5.4/2.8.10 have reports but no `ledger.json` entries; `tests/results/CEIT/2.9.25/` empty | §2.2.1 | Authorize ledger/doc reconciliation task (M.2/M.3 bookkeeping) |
| R-7 | Round-trip contract definition authority stays with tech lead (C-Q6) | §4.6 | M.1/M.2 will propose the round-trip contract for sign-off before finalization |

## 9. M.0 Closure Statement & Request for Approval

### 9.1 Closure conditions (directive)

| # | Condition | Status |
|---|---|---|
| 1 | `state-of-the-union.md` complete | ✅ this document |
| 2 | All templates filled (A, B, C, D, E) | ✅ §2.2 (A), §2.4 (B), §3.3 (C), §4.2 (D), §2.5 (E) |
| 3 | All evidence collected | ✅ §7 mapping; drafts A/B/C preserved as appendices |
| 4 | All drift vectors catalogued | ✅ §3.8 (101 rows: benign 78 / breaking 19 / structural 3 / semantic 1) |
| 5 | All IR overlaps catalogued | ✅ §4.3-§4.4 (+ C-Q1 §4.5) |
| 6 | All cognition surfaces mapped | ✅ §2 (43 subpackages + integration module, 100% classified) |
| 7 | Implementation grounding register (session log §8) updated | ✅ M.0.D applied (see session log) |
| 8 | Request approval to proceed to M.1 | ✅ below |

### 9.2 Request

**Zed requests tech-lead approval to close M.0 and proceed to M.1 — Unified Grammar
Model (EBNF ≡ ANTLR4).** M.1 will consume: the drift table + reconciliation plan
(§3.3, §3.9), the C-Q1 map-and-extend verdicts (§4.5), the canonical-artefact
contract recommendation (§3.9), and the ratification items R-1…R-7 (§8.2). No
grammar/IR mutation has occurred in M.0; the mutation gate remains closed until
M.0 is approved and M.1 steps are individually chartered.

---

**Prepared by:** Zed (GC) · **For:** Calum (figurativelycthulhu, tech lead)
**Session:** HITL-3 / Batch-M · Evidence appendices: `conversation_history/HITL-3/Batch-M/m0-drafts/{A-cognition-inventory,B-grammar-drift,C-ir-surface-map}.md`