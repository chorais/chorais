# M.4.2 — Implementation Surface Ownership Review

**Batch:** HITL-3 / Batch M
**Phase:** M.4.2 — Implementation Surface Ownership Review
**Authority:** Calum (Tech Lead) — directive issued 2026-09-29
**Executor:** Zed (GC)
**Status:** COMPLETE — PAUSED UNDER M-S7 (analysis only; no code mutations performed)
**Governing rulings in force:** ADR-0092 · M-S7 · M-S8 · M-S9 · M-S10 · C-Q1/AF-6 · C-Q6 · Q-M4-1 (NATOS Option C — not re-litigated) · D-1..D-10

---

## 0. Purpose and Method

M.4.2 does not design anything new. It answers one question for every M.4.1
implementation stage:

> **What already owns this intent?**

…before answering *"where should new code be written?"*.

**First principle (directive):** we are wiring the existing Cognition Engine
into Chorais — not building a replacement, a parallel engine, or a second
execution path. The bridge must be as thin as possible and must not become
another runtime.

**Burden of proof:** mutation first, extension second, creation last (M-S10).

**Evidence rules:**

- Every ownership claim is anchored to `file:line` in this repository.
- Importer censuses were run repo-wide (`chorais/**/*.py`) for every candidate
  surface; classification derives from *observed* reachability, not docstrings.
- Documentation is treated as declaring intent; implementation is treated as
  declaring reality. Where they disagree, both are recorded.
- Where the directive required a *prove* (e.g. "prove whether a new module is
  required"), the proof is stated explicitly with the alternatives considered.

**Companion deliverables (same phase):**

| Document | Covers |
|---|---|
| `docs/design/cognition/cognition-entrypoint-analysis.md` | WS B in full |
| `docs/design/cognition/duplicate-intent-matrix.md` | WS E in full |
| `docs/design/cognition/m4-vs-m5-boundary-analysis.md` | WS G in full |

---

## 1. Workstream A — Contract Ownership Analysis

### 1.1 What exists today

Three distinct "contract" surfaces exist inside cognition, plus the
documentation-owned contract family:

**A1. `cognition/contracts/` — CEG 1.0 Contract Evolution Guards (governance machinery, not data contracts).**

- `cognition/contracts/contract_runtime_integration.py:1-15` — "CEG 1.0: Contract
  Evolution Guards — Runtime Integration. Integrates CEG 1.0 into runtime with
  EE-1.0 extensions." Contains `ContractEvolutionExecutor`
  (`check_contract_evolution` / `check_batch_evolution`, :122-132), version/diff/
  violation logs (:122-127) and audit trail.
- Supporting modules: `contract_version.py`, `contract_diff.py`,
  `contract_compatibility.py` (compatibility validation :1-11),
  `contract_evolution_guard.py` (freeze enforcement :1-11).
- `cognition/contracts/__init__.py` is **empty** (0 bytes, verified).
- **Importer census:** only internal CEG imports + `tests/cognition/contracts/*`
  (5 test files). No production consumer. **Status: Dormant (governance machinery, test-covered).**

**A2. `cognition/engine/contracts.py` — CCE engine data models.**

- Header: "CCE Contract & Data Models — Authoritative contract:
  `docs/design/chorais/cognition-engine-api.md`".
- Frozen dataclasses: `PersonaModel` (:19-34), `ClusterModel` (:37-52),
  `GovernanceContext` (:60-68 — profile_id / policy_version / rights),
  `ExecutionContext` (:76-91 — execution_id, request_id, input_payload,
  user_intent, risk_level, cluster_type, governance, determinism_seed,
  routing_metadata, metadata), `PersonaExecutionResult` (:99-117),
  `ConsensusResult` (:125-141), `ClusterExecutionResult` (:149-159),
  `CognitionExecutionResult` (:167-177 — output_payload, output_type, metadata,
  trace_hash).
- This is the engine's **data-model** surface: the closest existing carrier for
  delegation request/response semantics (ExecutionContext already carries
  execution id, payload, governance, determinism seed).
- **Status: Active** (consumed by the engine facade, orchestrator, CLI harness,
  simulation, tools, UI, verification).

**A3. Documentation-owned contract family (declared intent):**

- **CIC 1.0** — `docs/design/cognition/cognitive-input-contract.md` ("canonical
  input envelope for the cognition engine… internal representation before
  rendering", Final).
- **CRC 1.0** — `docs/design/cognition/cognitive-response-contract.md`
  ("canonical output envelope… Final, Locked").
- **EE-1.0** — `docs/design/cognition/execution-envelope-contract.md`
  ("provenance wrapper that sits *outside* the CRC-1.0 envelope", Final Locked;
  defines the CEIT-1.8 → CEIT-1.9 → CEIT-1.10 layering).
- **CEIT-2.x family** — `docs/design/cognition/contract-hardening-plan.md`
  (CEIT-2.4.3, DESIGN-ONLY): names the missing contracts CTC-R 1.0 (tool
  results), safety-lattice interaction (CEIT-2.3), tool invocation (CEIT-2.4) —
  13 gaps total.
- The ECE builder independently confirms the intended stitching family:
  `cognition/e2e_envelope/ece_builder.py:195-207` requires contracts
  `["cic", "crc", "cec", "cmc", "ctc_r", "pec", "qnc"]`.

### 1.2 Ownership verdict for the ADR-0092 delegation contract family (M.4.1 Stage 1)

**Required proof:** is a new module (`cognition/delegation/contracts.py`, D-3)
required, or should an existing surface be extended?

| Candidate | Why insufficient | Evidence |
|---|---|---|
| Extend `cognition/contracts/` | It owns contract-*evolution governance* (versioning/diff/guard), not boundary data contracts. Placing DelegationRequest/DelegationResponse here would conflate governance machinery with boundary payloads and give a dormant surface production authority in the same mutation. | `contract_runtime_integration.py:1-15`; empty `__init__.py`; test-only importers |
| Extend `cognition/engine/contracts.py` | It owns **engine-internal** CCE models under the `cognition-engine-api.md` authority. D-3 ruled the delegation family is *conceptually a Boundary Contract, not a Cognition internal type*. Extending here would make the boundary contract engine-internal — the engine would own the contract for its own ingress, weakening the Chorais↔Cognition separation ADR-0092 mandates. | `engine/contracts.py:1-5` (authority pointer); D-3 caveat; ADR-0092 §Delegation Model |
| Extend `cognition/crc/` (CIC/CRC chain) | CIC/CRC are **locked** persona/provider-facing payload contracts (CIC = pre-render input; CRC = provider output). Delegation request/response are *authority-boundary* contracts that wrap/transport these, not the payloads themselves. Also M-S8-conservative: locked contracts are not extension targets for new semantics without a ruling. | `cognitive-input-contract.md:1-6`; `cognitive-response-contract.md:1-4` |
| Extend `cognition/execution_integration.py` | Phase 8B.9 CLI-diagnostics pipeline; the pseudo-envelope family D-10 retires. Extending a retirement target is non-compliant. | `execution_integration.py:1-13,247-275` |
| Extend NATOS directly | Q-M4-1 Option C makes NATOS the boundary *representation*, not the contract *definition* owner. Kind/schema registration extends NATOS (Stage 2); the conceptual contract family still needs a definition home. | `natos/natos_envelope.py:1-9` |

**Verdict: NEW module required — `cognition/delegation/contracts.py`, exactly as
ruled in D-3.** Justification: no existing surface owns cross-authority boundary
semantics; every candidate extension either (a) conflates governance machinery
with boundary payloads, (b) makes the boundary contract engine-internal, or
(c) targets locked/retiring surfaces. The new module must carry the D-3 caveat
in its documentation: *physically resident in Cognition, conceptually a Boundary
Contract — not a Cognition internal type*.

**Duplicate-intent risks carried by this verdict (see duplicate-intent-matrix.md):**

- **HIGH RISK D-3a:** `ExecutionContext` name collision —
  `cognition/engine/contracts.py:76-91` vs the runtime `ExecutionContext`
  (e.g. `chorais/runtime/provider_runtime.py:239-249` signature). The delegation
  contract family must not add a third context type; it should *reference or
  wrap* engine ExecutionContext, and translation to the runtime context happens
  at the seam, owned by Chorais.
- **HIGH RISK D-3b:** the engine `CognitionExecutionResult` (:167-177) vs the
  `engine/__init__.py` stub result (:92-97) — response contract work must be
  anchored on the typed model in `contracts.py`, never the stub.

### 1.3 Contract governance ownership

- **CEG 1.0 (`cognition/contracts/`)** is the existing contract-evolution
  governance owner. It is dormant but is the natural surface to eventually
  register the delegation contract family for version/diff governance — as an
  *extension of governance onto the new family*, not as the family's home.
- **XM8 pin registry** remains the repo-wide surface-integrity authority
  (M.2 ruling §3.3; re-pin discipline applies to the new module at
  implementation time).

---

## 2. Workstream B — Cognition Entry-Point Analysis (summary)

Full analysis: `cognition-entrypoint-analysis.md`. Headline verdicts:

1. **`cognition/engine/runtime.py` (`CognitionEngineRuntime`, :36-96) is the
   genuine authoritative ingress** — a real facade (hooks/memory/behaviour/
   epistemic_ops/weights/consensus/metadata/validator/trace/governance), with
   `execute(cluster_model, persona_models, context) -> CognitionExecutionResult`
   and `execute_persona_only` (:98). It stamps governance results into
   metadata. Known defect: TAB indentation.
2. **`cognition/engine/__init__.py:455-513` is a stub duplicate of the same
   class name** (NotImplementedError bodies, :3-10 "the implementations are
   stubs"). Import ambiguity is a live trap: `from cognition.engine import
   CognitionEngineRuntime` yields the stub; `from cognition.engine.runtime
   import CognitionEngineRuntime` yields the real facade. All observed
   consumers import from `cognition.engine.runtime` (verified: cli/main.py:7,
   simulation/cli.py:6, tools/benchmark.py:5, tools/debug_personas.py:5,
   ui/persona_viewer.py:6, verification/runner.py:11,
   chorais/cli/cognition_integration.py:36). No consumer currently imports the
   stub variant.
3. **The only full engine+provider loop lives in the cognition CLI harness**
   (`cognition/cli/main.py:100-171`): resolve → facade execute → pick persona →
   build prompt → `client.generate(...)` (:140-141). The engine itself never
   invokes a provider (`orchestrator.py:176-243` — output_payload is the built
   prompt; confidence/dissent/score fabricated :230-231,:237).
4. **Chorais-side cognition CLI surfaces are unwired.** `chorais/cli/main.py`
   contains **zero** occurrences of "cognition" (verified by grep) — neither
   `cognition_commands.py` (`setup_cognition_commands` :176-186) nor
   `cognition_integration.py` (`register_cognition_subcommand` :59-69) is
   registered anywhere. Both are defined-but-unreachable. `cognition_integration.py`
   is additionally stub-filled (placeholder result :243-250, fabricated trace
   timestamps :377-386, fabricated registry data :328-341, stub replay
   :413-419). HIGH RISK duplicate-intent pair (matrix #6).
5. **`cognition/execution_integration.py` (Phase 8B.9)** is reachable only from
   the unregistered `cognition_commands.py` and
   `tests/phase8b9_integration_tests.py:23-25`. **Status: Dormant/tooling.**
   This is the Stage 5 retirement target (D-10).
6. **Answer to the directive question:** `CognitionEngineRuntime` (the
   `engine/runtime.py` facade) is *genuinely* authoritative, not merely active —
   it is the only complete, tested, governance-stamping ingress. But its only
   consumers are harnesses/tests; no production Chorais path reaches it.

---

## 3. Workstream C — Execution Path Ownership

### 3.1 Path 1 — Production: Chorais → Provider (no cognition)

```
chorais run
  → cli/main.py:1011-1108 (run path)
  → runtime executors (persona/cluster/assembly; runtime_loop_v2.py:20-28 states incl. PERSONA_GATED)
  → persona_executor.py:135-139 execute → :326-405 _invoke_provider (X.9 gate)
  → provider/backend/interface.py:71-81 invoke_provider_backend (canonical contract)
  → execution/provider/execution_runtime.py:96-105 ProviderExecutionRuntime (retry/fallback)
```

- Provider invocation authority today: `chorais/runtime/provider_runtime.py:239-249`
  (`invoke_provider`, X.9-gated) and `provider/backend/interface.py` — with
  `runtime/provider_runtime.py:361-365` fallback.
- **Cognition is absent from this path entirely.** (`persona_executor.py:724-731`
  merges `persona_ir.cognition` + `config` into ValueIR fields — authored
  cognition reaches the runtime as data, not as an engine call.)

### 3.2 Path 2 — Cognition harness: CLI → Engine → Provider

```
cognition/cli/main.py:100-171
  → cli/resolve.py → cognition/registry/resolve.py (stdlib + optional runtime_hub)
  → engine/runtime.py facade execute → orchestrator 12 stages (no provider)
  → cli-side provider call :140-141 via provider/dispatcher.py
  → print result + trace_hash
```

- This is a **development/validation harness**, not a production runtime path.
- Resolution authority: `cognition/registry/resolve.py:289-317`
  (`resolve_reference`) — path/stdlib scopes, plus a **dormant runtime-hub
  preference** (`_resolve_from_runtime_hub` :159-181) that already knows how to
  resolve persona/cluster artifacts from a `RuntimeRegistryHub`
  (`entry.adapter` coercion :179). **This is the existing seam for D-2
  registry-resolved actor references — implemented, unwired.**
- `cognition/cli/resolve.py:9-24,27-38` are thin wrappers already carrying the
  optional `runtime_hub` parameter (TYPE_CHECKING import of
  `chorais.execution.hub.RuntimeRegistryHub` :9-11).
- Note: `cognition/registry/resolve.py:9-10` imports
  `chorais.core_identity` and `chord.stdlib.loader` — a live, bidirectional
  coupling point between cognition and chorais/chord. (This corrects the
  earlier working assumption that cognition had zero chorais imports; the
  correct statement is: cognition's *engine* has zero chorais imports, but its
  *registry resolution layer* already imports from both.)

### 3.3 Path 3 — Dormant CEIT chain (CIC → EE-1.0)

```
CIC-1.0 → CEIT-1.5 provider_invoker (cognition/invocation/provider_invoker.py:10-106)
        → CEIT-1.7 normalised output
        → CEIT-1.8 crc_assembler (crc_assembler.py — deterministic logical core)
        → CEIT-1.9 execution_wrapper (CRC-1.0 envelope, sha256 trace_hash)
        → EE-1.0 skeleton (crc/replay_envelope.py — replay_id uuid4, utcnow)
```

- **Importer census:** test-only (`tests/cognition/test_crc_assembler.py:1-11`,
  `test_execution_wrapper.py:1-11`). No engine, CLI, or runtime consumer.
- Status: **Dormant** — a fully designed deterministic response chain with no
  production caller. HIGH RISK duplicate-intent vs provider invocation
  (`invoke_provider` name collision with
  `chorais/runtime/provider_runtime.py:239` — matrix #2).

### 3.4 ADR-0092 mapping

| Path | ADR-0092 disposition |
|---|---|
| Path 1 (Chorais runtime) | **Preserved** — this is the workflow-execution authority; the D-1 seam is inserted at the persona gate; provider invocation ownership under Chorais is untouched. |
| Path 2 (cognition CLI) | **Preserved and extended** — the facade (`engine/runtime.py`) becomes the delegation ingress; the CLI remains the harness that proves the loop end-to-end. |
| Path 3 (CEIT chain) | **Retire or subsume — decision package required.** Its deterministic-core discipline (CEIT-1.8: no timestamps/hashing; canonical key order) is exactly the model the response contract needs, but its provider invocation (CEIT-1.5) duplicates the engine's gap and the runtime's authority. Options are put to the tech lead in §8 Stage 3 / M.5. |

---

## 4. Workstream D — NATOS Ownership Analysis (Option C; not re-litigated)

### 4.1 Existing NATOS ownership map (schema / kinds / construction / conversion / hydration / identity / versioning)

| NATOS responsibility | Owning surface | Status |
|---|---|---|
| Envelope schema V1 + kind/type taxonomy | `chorais/natos/natos_envelope.py:1-9,24-80` (8 kinds; types incl. `CALL_PROVIDER`, `CALL_TOOL`, `CALL_PERSONA`, `MESSAGE_EVENT`) | Active schema; **no delegation/cognition type exists** — Stage 2 gap |
| Envelope schema V2 ("canonical envelope structure for Phase 8B.10+") | `chorais/natos/natos_envelope_v2.py:1-16` (natos_version, engine_id, llm_providers, fragment_versions, abyss_refs, governance, runtime_result) | Active in CLI v2 consumers; **duplicates the `NatosEnvelopeType` enum** (:32-43) — matrix #5 |
| Envelope construction/converters | `chorais/natos/envelope_converters.py:1-23` (Batch F factory; runtime envelopes → NatosEnvelope) | Dormant (no production converter callers found) |
| Execution identity | `chorais/natos/execution_identity.py:1-13,23-37` — `ExecutionIdentity`: deterministic hash-based `execution_id` ("stable under replay"), instance `run_id`, replay `play_id` | Dormant module; **this is the D-8 alignment anchor** |
| Versioning enforcement | `chorais/natos/versioning_enforcement.py:1-33` (RELAXED/STRICT/MIGRATION) | **Active** — consumed by `cli/versioning.py:18-25`, `execution/versioning.py:14-23`, `distributed/versioning.py:15-18` |
| Payload overflow routing | `chorais/natos/payload_routing.py:1-8` (`ContentRef` → `abyss://<execution_id>/<object_id>`) | Dormant; relevant for large context/memory payloads in delegation |
| Determinism hardening | `chorais/natos/determinism_hardening.py:1-8` (Phase 4B canonical serializer, error normalization) | Dormant/tooling |
| Hydration | `chorais/natos/hydration.py`, `cli_hydration.py` | Dormant except SDK |
| SDK envelope construction | `chorais/sdk/hydration.py:76-88`, `sdk/envelopes.py:19-23` (real NatosEnvelope V1 construction), `sdk/abyss_resolver.py:13-17` | Active (SDK surface) |
| CLI v2 consumers | `cli/unified_executor.py:19-21`, `cli/abyss_commands.py:12-17`, `cli/governance_commands.py:17-19` | Active (their own commands) |
| Live run-path output | `cli/main.py:1045-1054` — hand-rolled envelope-*shaped dict* using `NatosEnvelopeType.RUNTIME_SUCCESS.value` as a string (:1013 import); **not** an actual NatosEnvelope construction | Active-but-shape-only |

### 4.2 Delegation kinds — Batch F reuse vs second NATOS representation

- The ruled position (Q-M4-1 Option C) requires DelegationRequest /
  DelegationResponse to exist as NATOS kinds at the boundary.
- **Today no delegation kind exists in either taxonomy.** V1's kind list
  (runtime/language/registry/memory/call/message/output/abyss,
  `natos_envelope.py:24-33`) has `call.*` (provider/tool/persona) which is
  conceptually adjacent, but a `delegation.*` family is absent. V2's taxonomy
  (:32-43) is narrower still.
- **Reuse path (recommended):** extend the existing taxonomy + converters +
  identity modules inside `chorais/chorais/natos/` (mutation, not creation).
  Creating a parallel cognition-side NATOS representation is **prohibited**
  (directive WS D: "accidentally create a second NATOS representation… is
  prohibited"); confirmed compliance: `cognition/**` has **zero** natos imports
  (verified; only the unwired `chorais/cli/cognition_*.py` files import natos).
- **Open decision package for implementation mode (not decided here):** which
  taxonomy is extended — V1 (`natos_envelope.py`, richer taxonomy, used by SDK
  hydration) or V2 (`natos_envelope_v2.py`, "canonical for Phase 8B.10+"
  per its own docstring, used by unified_executor/abyss/governance commands)?
  The duplicate `NatosEnvelopeType` enum must be reconciled by whichever choice
  is made. This is flagged, not resolved (Ruling 3 model).

---

## 5. Workstream E — Duplicate Intent Analysis (summary)

Full matrix: `duplicate-intent-matrix.md`. The HIGH RISK candidates:

1. **`CognitionEngineRuntime` dual definition** — real facade
   (`engine/runtime.py:36-96`) vs stub (`engine/__init__.py:455-513`). Same
   name, two classes, import-path-dependent resolution.
2. **`invoke_provider` name collision** — `chorais/runtime/provider_runtime.py:239`
   (X.9-gated, live) vs `cognition/invocation/provider_invoker.py:10` (CEIT-1.5,
   dormant). Same name, different signatures/contracts, duplicate intent
   (provider invocation).
3. **`ExecutionContext` name collision** — runtime context vs
   `cognition/engine/contracts.py:76-91`. Different semantics; bridge must
   translate at the seam.
4. **`replay_envelope.py` filename collision** — `cognition/crc/replay_envelope.py`
   (EE-1.0 wrapper skeleton) vs `cognition/replay/replay_envelope.py` (RDE 1.0
   schema). Same filename, different semantics.
5. **`NatosEnvelopeType` duplicate enum** — `natos_envelope.py:36-80` vs
   `natos_envelope_v2.py:32-43`.
6. **Competing unwired `chorais cognition` CLI designs** —
   `cognition_commands.py` (semantic pipeline) vs `cognition_integration.py`
   (engine runtime, stubs). Both unregistered.
7. **Envelope-family proliferation** — Runtime ExecutionEnvelope, ScenaExecutionEnvelope,
   EE-1.0, NATOS envelope, pseudo-envelope (D-10), plus the **sixth family ECE
   1.0** (`cognition/e2e_envelope/`, verification-only — sole external consumer
   is `cognition/final_verification/fvc_failure_classifier.py:9-16,154-166`).
8. **Provider dispatch duplication** — `cognition/provider/dispatcher.py`
   (env/config-driven client factory; call sites only `cognition/cli/main.py:141`
   + `simulation/persona_scoring.py:43`) vs Chorais provider backend/registry
   (X.9-gated). Which dispatch serves delegated cognition is a **decision
   package** for implementation mode (flagged; not decided).

---

## 6. Workstream F — Implementation Surface Review (per M.4.1 stage)

Mutation-first ordering applied to each stage. "New file required?" is answered
with proof.

### Stage 1 — Delegation contract family + MP-5 packaging fix

| Item | Verdict |
|---|---|
| Existing authoritative surface | None owns boundary contracts (proof: §1.2). Governance side: `chorais/runtime/orchestration/identity_governance.py:597-605` **already owns `DelegationProfile`** (max_depth / allowed_targets / forbidden_targets / require_explicit) inside `GovernanceProfile` (:776-803, with `delegation_rules` auto-derivation), exposed via `orchestration/__init__.py:93-97,276-280` and exercised by live EffectiveIR governance resolution (`tests/unit/test_governance_surfaces_metadata_x562.py:58-97`). Also `GovernanceSurfaceBinding.delegation_surface` (:1045-1062) and `ConfidenceProfile.delegation_confidence` (:653-664). **The delegation *policy* owner exists in the runtime; the delegation *contract* owner does not.** |
| Recommended mutation surface | CREATE `cognition/delegation/contracts.py` (D-3) + CREATE `cognition/delegation/__init__.py` |
| New file required? | **YES** — proof by elimination in §1.2. Must document the boundary-owned caveat. |
| Duplicate-intent risk | HIGH (matrix #1/#3) — must anchor response on typed `CognitionExecutionResult` (contracts.py:167-177), never the stub; must not mint a third ExecutionContext. |
| Governance impact | New XM8 pin; CEG 1.0 registration candidate; DelegationProfile (runtime governance) is the enforcement side of the same concept — the contract family must be designed to carry what `DelegationProfile` already governs (allowed/forbidden targets, require_explicit). |
| Rollback impact | Purely additive (new module); rollback = delete module + pin. |

**MP-5 packaging fix:** `cognition/crc/` and `cognition/replay/` lack
`__init__.py` (verified listings; importable only as namespace packages);
`cognition/contracts/__init__.py` is empty. Adding the two missing
`__init__.py` files is a packaging mutation with zero semantic change.

### Stage 2 — NATOS delegation kinds (Batch F reuse)

| Item | Verdict |
|---|---|
| Existing authoritative surface | `chorais/chorais/natos/` — taxonomy (`natos_envelope.py` / `natos_envelope_v2.py`), converters (`envelope_converters.py`), identity (`execution_identity.py`), versioning (`versioning_enforcement.py`) |
| Recommended mutation surface | Extend the chosen taxonomy file + `envelope_converters.py` + `execution_identity.py` |
| New file required? | **NO** (extension of Batch F assets) — except the taxonomy-choice decision may justify one new converter module *inside* natos if V1/V2 reconciliation demands it; keep creation last. |
| Duplicate-intent risk | MEDIUM — the V1/V2 duplicate enum (matrix #5) must not become a V3. |
| Governance impact | XM8 re-pin of natos files; versioning_enforcement consumers (execution/versioning etc.) must accept the new kinds — RELAXED mode default means low break risk (:28-33). |
| Rollback impact | Additive enum entries + converters; rollback = revert additions. |

### Stage 3 — Chorais seam wiring (D-1 persona-gated seam)

| Item | Verdict |
|---|---|
| Existing authoritative surfaces | Seam site: `chorais/runtime/persona_executor.py` X.9 gate region (:326-405; execute :135-139). Runtime state: `runtime_loop_v2.py:20-28` (PERSONA_GATED state exists). Ingress: `cognition/engine/runtime.py:36-96` facade (`execute` / `execute_persona_only`). Resolution: `cognition/registry/resolve.py:159-181` dormant runtime-hub path + `cognition/cli/resolve.py` wrappers. Registry: `chorais/execution/hub.py` RuntimeRegistryHub (owns `personas`/`clusters` registries — the resolver already speaks its shape, :173-179). |
| Recommended mutation surfaces | (a) `persona_executor.py` — insert delegation decision point at the persona gate; (b) `engine/runtime.py` — extend facade with a delegation ingress method (receive request contract, return response contract); (c) activate the `runtime_hub` parameter path in resolution. |
| New file required? | **NO for the bridge mechanism itself** (mutation + extension of existing facades). A thin adapter *may* be required to coerce `RuntimeRegistryHub` artifacts into `PersonaModel` — but `resolve.py:_coerce_runtime_model` (:277-286) + `chord_adapter.py` (`materialize_persona_ir` / `materialize_cluster_ir`) already own that coercion; extend, don't create. |
| Duplicate-intent risk | HIGH — the engine orchestrator's fabricated persona execution (:230-231,:237) and the stub `engine/__init__.py` must not be mistaken for ingress. Fan-out (`cluster_executor.py:55-78`) and assembly (`assembly_executor.py:85-97`) remain **unchanged** per directive. |
| Governance impact | Delegation must consult the existing `DelegationProfile` (allowed_targets/forbidden_targets/require_explicit) at the seam; X.9 gate order must not be bypassed (M-S9: gate semantics are authored semantics). |
| Rollback impact | Seam code paths behind the delegation decision point; rollback = disable delegation path (fall back to in-process provider call), no state migration. |

### Stage 4 — D-8 determinism lifecycle (gated on final ratification)

| Item | Verdict |
|---|---|
| Existing authoritative surfaces | Runtime: `runtime/determinism_contract.py:181-186,222-229` (tool_invocation_counter precedent — the pattern a delegation counter extends). NATOS: `execution_identity.py` (deterministic execution_id vs run_id vs play_id). |
| Recommended mutation surface | `natos/execution_identity.py` extension (delegation counter + fresh-execution guard fields) + seam wiring from Stage 3. |
| New file required? | **NO** — extend ExecutionIdentity. |
| Duplicate-intent risk | MEDIUM — do not invent a second identity scheme beside ExecutionIdentity; the x8133 lesson (M.2 closure) forbids new wall-clock inputs into identity. |
| Governance impact | Final ratification of D-8 happens during implementation review (ruled); the readiness §9 lifecycle is the proposal of record. |
| Rollback impact | Identity fields are additive; rollback = revert to pre-counter identity inputs (hash stability tests must be re-run). |

### Stage 5 — Pseudo-envelope retirement (D-10)

| Item | Verdict |
|---|---|
| Existing authoritative surface | `cognition/execution_integration.py` (Phase 8B.9) — the pseudo-envelope is the envelope stage (:247-275, `envelope_type: f"cognition.{cli_source}"`, `cognition_version: "8b9"` :266) inside a six-handler diagnostics pipeline (trace/profile/replay/determinism/lineage/distributed) + `CognitionIntegrationRegistry` (:503-513). |
| Consumers | Only unregistered `cognition_commands.py` + `tests/phase8b9_integration_tests.py:23-25`. **No production reachability.** |
| Recommended mutation surface | DELETE-or-EXCISE decision package: (a) retire the entire Phase 8B.9 file + its tests, or (b) excise only the envelope stage and retain diagnostics handlers. Directive D-10 says "retire it when the delegation seam becomes real — replace rather than preserve"; the replacement is the D-3 contract family + NATOS kinds, which argues for full retirement **if** no handler has independent value. The handlers are heuristic analysis stubs (normalize/analyze/infer/aggregate); their diagnostics value is duplicative of `cognition/trace/engine.py` (hash-chained, live). |
| New file required? | **NO** — this is a retirement. |
| Duplicate-intent risk | The retirement removes a duplicate intent (pseudo-envelope vs delegation contract vs NATOS envelope). |
| Governance impact | XM8 prune of retired surfaces; `tests/phase8b9_integration_tests.py` retirement in the same mutation; `cognition_commands.py` (its only consumer) is already unregistered dead code — retirement candidate in the same ruling. |
| Rollback impact | Deletion is not trivially reversible — require the XM8 pin + test archive before deletion (rollback = git revert). |

### Stage 6 — Renderer query wiring

| Item | Verdict |
|---|---|
| Existing authoritative surface | `cognition/provider/render.py:7-32` (query key never emitted → USER section empty, :9,:29-30); consumed by provider backends (`azure.py`, `claude.py` import `render_text_prompt`). |
| Recommended mutation surface | `cognition/provider/render.py` + regression pin via `cognition/prompt_builder/persona.py:59-100` contract tests. |
| New file required? | **NO**. |
| Duplicate-intent risk | None. |
| Governance impact | Restores authored query semantics reaching providers (M-S9 family: this is a *repair*, not redesign). |
| Rollback impact | Trivial revert; contract test protects. |

**WS G boundary note:** Stage 6 straddles the A/B line (bridge demo needs it;
the defect is cognition-internal). Classified **B (M.5 candidate)** in
`m4-vs-m5-boundary-analysis.md` §2, with the pull-forward risk stated — final
placement is a tech-lead ruling at implementation mode.

---

## 7. Final Assessment Matrix

Status legend: **Active** = reachable from a production entry point ·
**Dormant** = implemented + tested, no production caller · **Tooling** =
developer/debug/benchmark surface · **Simulation** = simulated decisions, no
real provider · **Legacy** = superseded implementation retained · **Unknown** =
insufficient evidence.

| Surface | Authority Owner | Status | ADR-0092 Role | Keep | Extend | Replace | Retire | Notes |
|---|---|---|---|---|---|---|---|---|
| `cognition/engine/runtime.py` facade | Cognition (engine) | Active (harness-reachable) | **Ingress** (ADR-0092 receive point) | Yes | Yes | No | No | Extend with delegation ingress; TAB-indent defect → M.5 |
| `cognition/engine/__init__.py` stub class | Cognition (legacy stub) | Legacy | None | Yes (file) | No | No | Partial | Remove duplicate class at M.5 (stub consolidation) |
| `cognition/engine/contracts.py` (CCE) | Cognition (engine) | Active | Engine data models; response carrier | Yes | Yes | No | No | Response contract anchored here; never the stub result |
| `cognition/engine/orchestrator.py` | Cognition (engine) | Active | Cognitive execution | Yes | Later | No | No | Fabrication zone :230-237 → M.5 |
| `cognition/delegation/contracts.py` (proposed) | Boundary (physically cognition) | Missing | **Request/Response contracts** | — | — | Create | — | D-3; boundary-owned caveat mandatory |
| `cognition/contracts/` (CEG 1.0) | Cognition (governance) | Dormant | Contract evolution governance | Yes | Yes | No | No | Register new family when it exists; not its home |
| `cognition/crc/` (CEIT-1.5/1.8/1.9 + EE-1.0 skeleton) | Cognition (response chain) | Dormant | Deterministic response discipline | Decision | Decision | Decision | Decision | Path 3 disposition = decision package; CEIT-1.8 discipline is the response-contract model |
| `cognition/replay/` (RDBC 1.0 / RDE 1.0) | Cognition (replay) | Dormant | Cognitive-side replay provenance | Yes | Later | No | No | Cognition-internal; D-7 keeps replay authority with Chorais |
| `cognition/e2e_envelope/` (ECE 1.0) | Cognition (verification) | Dormant | Verification envelope (6th family) | Yes | No | No | No | Sole consumer = final_verification FVC gate |
| `cognition/final_verification/` (FVC) | Cognition (verification) | Dormant | Verification failure gates | Yes | No | No | No | Paired with ECE |
| `cognition/execution_integration.py` (Phase 8B.9) | Cognition (CLI diagnostics) | Dormant/Tooling | Pseudo-envelope → **Retire** (D-10) | No | No | Replace | Yes | Stage 5; scope decision package |
| `cognition/runtime_orchestration/` (ROL/DRE/ELE/EMM/MES/ODE/OVC/OVC2) | Cognition (future-facing) | Dormant | None today | Yes | No | No | No | Test-only importers; future-facing per M.3.0-E; out of M.4 scope |
| `cognition/query/` (QNC 1.0) | Cognition (query normalisation) | Dormant | Query hygiene at ingress | Yes | Later | No | No | Candidate for delegation-request normalisation (M.5/later) |
| `cognition/invocation/provider_invoker.py` (CEIT-1.5) | Cognition (dormant invocation) | Dormant | None active | Decision | No | No | Decision | `invoke_provider` name collision with runtime |
| `cognition/io/validator.py` (IOValidator) | Cognition (engine) | Active (engine stage 1) | Input validation at ingress | Yes | Yes | No | No | Natural hook for DelegationRequest validation |
| `cognition/registry/resolve.py` | Cognition (registry) | Active (harness) | **D-2 actor resolution** | Yes | Yes | No | No | runtime_hub path :159-181 dormant — activate in Stage 3 |
| `cognition/registry/chord_adapter.py` | Cognition (registry) | Active (harness) | Chord→PersonaModel coercion | Yes | Later | No | No | Hardcoded weights/hooks :49,:125,:142 → M.5 |
| `cognition/cli/resolve.py` | Cognition (CLI) | Tooling | Harness resolution wrappers | Yes | Yes | No | No | Carries optional runtime_hub already |
| `cognition/cli/main.py` | Cognition (CLI harness) | Tooling | End-to-end harness (engine+provider) | Yes | Yes | No | No | The loop that proves delegation post-bridge |
| `cognition/simulation/` | Cognition (simulation) | Simulation | None for bridge | Yes | No | No | No | persona_scoring provider call site :43 |
| `cognition/tools/` (benchmark, debug_personas) | Cognition (tooling) | Tooling | None | Yes | No | No | No | Benchmark wraps engine stages |
| `cognition/ui/persona_viewer.py` | Cognition (tooling) | Tooling | None | Yes | No | No | No | Prompt preview via real facade |
| `cognition/debugger/` | Cognition (tooling) | Tooling | Trace debugging | Yes | No | No | No | Consumed by integration test :1-11 |
| `cognition/trace/engine.py` | Cognition (trace) | Active (engine) | **Cognitive trace owner** | Yes | Yes | No | No | Hash-chained :74-108; trace_hash feeds response contract |
| `cognition/memory/manager.py` | Cognition (memory) | Active (engine) | Read/reason/suggest only (D-4) | Yes | Later | No | No | Writes nothing :119-147 — M.5 (memory-output persistence) |
| `cognition/governance/arbiter.py` | Cognition (governance) | Active (engine) | Enforcement-only arbiter | Yes | Later | No | No | D-5 read-only envelope; arbitration → M.5 |
| `cognition/provider/` (base/dispatcher/backends) | Cognition (provider dispatch) | Active (CLI+simulation only) | Harness provider dispatch | Yes | Decision | No | No | Which dispatch serves delegation = decision package |
| `cognition/provider/render.py` | Cognition (provider) | Active | Renderer repair (Stage 6) | Yes | Yes | No | No | Query-key gap :29-30 |
| `cognition/prompt_builder/` | Cognition (engine) | Active | Prompt generation | Yes | No | No | No | persona.py:59-100 |
| `chorais/runtime/persona_executor.py` | Chorais (runtime) | **Active (production)** | **Seam site (D-1)** | Yes | Yes | No | No | X.9 gate region :326-405; delegation decision point; fan-out/assembly untouched |
| `chorais/runtime/provider_runtime.py` | Chorais (runtime) | Active (production) | Provider invocation authority | Yes | No | No | No | `invoke_provider` :239 — do not duplicate |
| `chorais/provider/backend/interface.py` | Chorais (provider) | Active (production) | Canonical backend contract | Yes | No | No | No | `invoke_provider_backend` :71-81 |
| `chorais/execution/provider/execution_runtime.py` | Chorais (execution) | Active (production) | Retry/fallback runtime | Yes | No | No | No | :96-105 |
| `chorais/runtime/orchestration/identity_governance.py` | Chorais (governance) | Active (production) | **DelegationProfile policy owner** | Yes | Yes | No | No | :597-605; seam must consult it |
| `chorais/execution/hub.py` (RuntimeRegistryHub) | Chorais (registry) | Active (production) | Registry authority for D-2 | Yes | Yes | No | No | Resolver already speaks its shape |
| `chorais/natos/` (schema/converters/identity/versioning) | Chorais (NATOS) | Active (partially) | **Boundary representation (Option C)** | Yes | Yes | No | No | Stage 2 mutation surface; V1/V2 enum reconciliation = decision package |
| `chorais/cli/main.py` | Chorais (CLI) | Active (production) | Workflow CLI; **no cognition surface** | Yes | No | No | No | Zero cognition registrations; run path emits hand-rolled envelope-shaped dict :1045-1054 |
| `chorais/cli/cognition_commands.py` | Chorais (CLI, dead) | Legacy (unregistered) | None | No | No | No | Yes | Sole consumer of execution_integration; retire with Stage 5 |
| `chorais/cli/cognition_integration.py` | Chorais (CLI, dead) | Legacy (unregistered) | None | Decision | No | No | Decision | Only chorais-package importer of CognitionEngineRuntime; stub handlers; competing design with cognition_commands.py |
| `chorais/cli/cli_output_wrapper.py` | Chorais (CLI) | Active-constructed, output-unused | NATOS-wrapped CLI output (Batch F) | Yes | Decision | No | No | Created at main:999 but unused afterward; NATOS output path dormant |
| `chorais/cli/runtime_cli.py` + `envelope_io.py` | Chorais (replay CLI) | Active (production) | **Workflow replay owner** | Yes | No | No | No | D-7 replay surface |

---

## 8. M.4 Conclusion — Authoritative Owners

| Concern | Authoritative owner | Basis |
|---|---|---|
| **Contract (delegation family)** | `cognition/delegation/contracts.py` (to be created; boundary-owned per D-3) | §1.2 proof by elimination; D-3 |
| **Contract governance (evolution)** | `cognition/contracts/` (CEG 1.0) — dormant, extends onto the new family | §1.3 |
| **Ingress (cognition)** | `cognition/engine/runtime.py` `CognitionEngineRuntime` facade | §2.1; genuinely authoritative, not merely active |
| **Execution (workflow)** | Chorais runtime executors + `runtime_loop_v2` (persona/cluster/assembly/scena) | §3.1 |
| **Execution (cognitive)** | Cognition orchestrator via the facade (defects → M.5) | §2.3, §3.2 |
| **Provider invocation (runtime)** | `chorais/runtime/provider_runtime.py` + `provider/backend/interface.py` (X.9-gated) | §3.1 |
| **Provider invocation (harness)** | `cognition/provider/dispatcher.py` — decision package for which dispatch serves delegation | §5.8 |
| **Response** | Typed `CognitionExecutionResult` (`engine/contracts.py:167-177`) extended by the response contract; CRC-1.0 discipline as the payload model | §1.2, §3.3 |
| **Replay** | Chorais (`cli/runtime_cli.py` + `envelope_io.py` + runtime determinism contract) — D-7: replay never re-delegates; cognition-side RDBC/EE-1.0 remain provenance surfaces | §7 matrix |
| **NATOS** | `chorais/chorais/natos/` — taxonomy/converters/identity/versioning; Option C boundary representation; V1-vs-V2 choice = decision package | §4 |
| **Determinism** | `chorais/runtime/determinism_contract.py` (counter precedent) + `natos/execution_identity.py` (deterministic execution_id) — D-8 lifecycle pending ratification | Stage 4 |
| **Trace (cognitive)** | `cognition/trace/engine.py` (hash-chained) | §7 |
| **Trace (runtime)** | Chorais provenance/session-log machinery (unchanged) | §3.1 |
| **Persistence** | Chorais (memory runtime, scena run_id-scoped ops, Abyss); cognition memory stays read/reason/suggest (D-4) | §7 |
| **Delegation policy** | `chorais/runtime/orchestration/identity_governance.py` `DelegationProfile` (pre-existing!) | §6 Stage 1 |
| **Actor resolution** | `cognition/registry/resolve.py` with runtime-hub preference activated | §3.2, Stage 3 |

---

## 9. M.5 Handoff (summary)

Full analysis: `m4-vs-m5-boundary-analysis.md`. Cognition-internal defects NOT
required to wire the bridge (Category B): fabricated execution (orchestrator
:230-237), absent provider execution in engine, inert consensus, inert
arbitration, adapter hardcoding (`chord_adapter.py:49,:125,:142`), hydration
loss, authored-semantic activation, governance annotation activation,
tool-use activation, memory write-path absence, stub consolidation
(`engine/__init__.py`), TAB indentation (`engine/runtime.py`), renderer
query-key gap (Stage-6 boundary case), `CognitionExecutionResult` stub vs
typed duality.

---

## 10. Final Question — Minimum Mutation Set

> *If the bridge were implemented tomorrow: what is the minimum set of existing
> authoritative surfaces that must be modified to make Chorais → Cognition →
> Chorais work correctly?*

**Answer — five surfaces (one new module, four extensions), plus two
conditionally-authorised mutations:**

1. **CREATE** `cognition/delegation/contracts.py` (+ `__init__.py`) — request/
   response contract family (D-3; the only *creation*).
2. **MUTATE** `chorais/chorais/runtime/persona_executor.py` — delegation
   decision point at the persona gate (D-1 seam; X.9-gated; consults the
   pre-existing `DelegationProfile`).
3. **EXTEND** `cognition/engine/runtime.py` — delegation ingress/egress on the
   facade (one ingress path, one response path).
4. **EXTEND** `cognition/registry/resolve.py` usage from the seam — activate
   the already-implemented `runtime_hub` resolution preference (D-2). *(No file
   change strictly required; wiring only. If coercion gaps surface, extend
   `chord_adapter.py` — mutation first.)*
5. **EXTEND** `chorais/chorais/natos/` — delegation kinds + converters +
   identity support (Stage 2; Option C boundary representation).

Conditionally authorised (gated on their rulings):

6. **Stage 4** — `natos/execution_identity.py` delegation-counter extension
   (D-8 final ratification at implementation review).
7. **Stage 5** — retire `cognition/execution_integration.py` (+ dead
   `cognition_commands.py`, + `tests/phase8b9_integration_tests.py`) per D-10
   (scope decision package: full-file vs envelope-stage excision).

**This satisfies the one-ness requirement:** one bridge (persona-gated seam),
one contract family (`cognition/delegation/contracts.py`), one ingress path
(facade), one response path (typed result → response contract → NATOS
boundary), one replay path (recorded result, never re-delegated), one
authoritative implementation per concern. Total new surface: **one module**.
Everything else is mutation or extension of the surfaces named in §8.

---

## 11. Compliance Statement

- **M-S7:** no code mutated in M.4.2; design documents only.
- **M-S8:** no renames; EE-1.0 untouched (skeleton recorded, not modified).
- **M-S9:** no semantic changes; findings only.
- **M-S10:** creation proven necessary by elimination (§1.2); every other
  recommendation is mutation/extension of an existing authoritative surface.
- **C-Q1/AF-6:** no IR family proposed; delegation contracts are boundary
  contracts, not IR.
- **C-Q6:** round-trip authority withheld; notes only.
- **Ruling 3:** all open architectural choices (NATOS V1-vs-V2 taxonomy, Path 3
  CEIT disposition, provider dispatch for delegation, Stage 5 scope,
  `cognition_integration.py` disposition, Stage-6 A/B placement) are surfaced
  as decision packages, not decided.

**Status: PAUSED UNDER M-S7 — awaiting tech-lead review and ruling.**