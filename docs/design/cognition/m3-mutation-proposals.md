# Batch M / M.3.0-H — Mutation Readiness Review & Mutation Proposals

| | |
|---|---|
| **Tranche** | HITL-3 / Batch M |
| **Phase** | M.3.0 (read-only analysis — no mutations) |
| **Directive item** | M.3.0-H — Mutation Readiness Review |
| **Status** | COMPLETE — **all proposals are PROPOSED, NOT EXECUTED**; mutation gate remains CLOSED pending M-S7 tech-lead approval |
| **Standing rules applied per proposal** | M-S8 (no rename without ownership proof) · M-S9 (no silent semantic degradation) · M-S10 (extension beats creation; new structure only with 4-part gap proof) · C-Q1 (map-and-extend) · C-Q6 (round-trip authority withheld) |

---

## 1. Mutation-Readiness Questions — Answered

### Q1. Where does cognition actually live today?
`cognition/` — a real, self-contained engine: facade `CognitionEngineRuntime` (`cognition/engine/runtime.py:36`), orchestrator (~417 LOC), 10 subsystems, real LLM clients, deterministic trace hashing, green tests via its own console script. It lives **nowhere in the chorais runtime execution path**: zero live import edges into it (all three inbound modules are dead hosts), and executors synthesize `cognition={}`. Authored chord cognition lives in `PersonaIR.cognition` / `ClusterIR.cognition` (`chord/ir/types.py:476`, :502) and dies at the hydration seam. *(Full evidence: `m3-state-of-the-union.md` §0.)*

### Q2. Which runtime components consume cognition?
**None semantically.** The envelope consumes cognition-derived bytes only as hash inputs (`RuntimePersona.to_canonical_dict` → envelope hash; the `configuration` property excludes cognition, `hydration.py:264-280`). No dispatcher, executor, registry, or hydration surface reads cognition as meaning. The only real consumers are engine-internal (`prompt_builder`, CLI, tools) and the R-G codec boundary (`value_ir_to_primitive`, types.py:123-134).

### Q3. Which provider components consume cognition?
**None.** Cognition bypasses the entire provider authority stack (env-driven dispatcher, `cognition/provider/dispatcher.py:20-30`; no registry, no X.9, no policy). Conversely the runtime never sees cognition's LLM usage. Full walk: `m3-provider-authority-analysis.md` §7.

### Q4. Which cognition features are documentation-only?
The contract set's enforcement claims: execution-layer enforcement (ELEC — "DESIGN"), memory-contract thresholds, tool-use wiring, persona behavioural invariants, and five of six provider docs (policy/routing/pack/v2/federation-selection). *(Gap register CG-CO-2, CG-CO-4, CG-CO-5, CG-CO-6, CG-PV-3.)*

### Q5. Which cognition features are runtime-real?
The engine itself: orchestrator, 10 subsystems, LLM clients, deterministic trace hashing, engine-side registry adapters (`chord_adapter.py` both paths), stdlib resolution (`cognition/registry/resolve.py:114-124`), e2e tests (`tests/integration/test_cognition_end_to_end.py:79`), and its own CLI (declared in `pyproject.toml:30-31` but broken by packaging, see MP-5).

### Q6. Which cognition paths are orphaned?
1. Authored cognition → execution (executors synthesize `{}`: `scena_executor.py:736-753`, `cluster_executor.py:150-156`, `sutarti/engine/runtime/engine.py:1545-1554`).
2. Hydration cognition path (prod caller omits `persona_effective_ir`, `runtime_cli.py:320`).
3. Hub-aware resolver (`registry/resolve.py:159-175`) — nothing cognition-bearing to coerce.
4. `RuntimePersona` (built only in tests).
5. All three CLI/integration host modules (`cognition_commands.py`, `cognition_integration.py`, `persona_resolver.py`).
6. MPDC certification results (no runtime consumer).
7. The entire `runtime_orchestration/` tree (45 modules, detached).

### Q7. What authority chain actually exists?
Authoring (`PersonaIR.cognition`, single source of truth) → lowering (lossless uses-merge) → Effective (`persona_cognition` pure / `fields` merged — **dual, no consistency owner**) → Model (**split**: adapter A merged-lossy vs adapter B pure-codec — **undecidable which is canonical**) → Registry (engine-side live; hub side metadata-only) → Hydration (**implemented, never fed in prod**) → Envelope (**hash-only**) → Execution (**orphaned**). Provider authority: selection = `select_provider` (`provider_runtime.py:102`); registry = hub-backed category registry (`providers/registry.py:57`); persona binding strongest override; routing/policy = none live.

### Q8. What ownership gaps are proven?
Thirty gaps catalogued in `m3-capability-gap-register.md` (5 ownership, 5 attachment, 6 contract, 5 integration, 2 typing, 3 provider, 4 runtime). The four load-bearing ones: **H4 dual-semantics boundary** (CG-OW-1/3), **stub-universe shadow** (CG-OW-2), **hydration unwiring** (CG-AT-2), **envelope/executor disconnect** (CG-AT-4).

### Q9. What mutations are evidence-backed?
The ten proposals in §3 below. Each is anchored to verified file:line evidence and classified against M-S8/M-S9/M-S10. None is authorised yet.

### Q10. Which mutations can be performed **without creating new structures**?
All of MP-1 through MP-7 and MP-10 can be executed with existing structures only (extension, wiring, retirement, diagnostics). MP-8 (orchestration disposition) is a ruling, not a build. MP-9 (envelope zoo) is deferred entirely under R-4. **No M.3 mutation requires a new IR type, a new adapter class family, or a new contract document** — this is the empirical confirmation of the M-S10 default.

---

## 2. Proposal Format

Each proposal records: **Gap class** (from the register) · **Evidence** · **Proposed action** (not executed) · **Rule compliance** (M-S8 / M-S9 / M-S10) · **Risk notes**.

---

## 3. Mutation Proposals

### MP-1 — Ratify the pure-surface PersonaModel boundary (path B); deprecate the merged path A
- **Gap class:** Ownership (CG-OW-1, CG-OW-3)
- **Evidence:** `cognition/registry/chord_adapter.py:40-50` (path A: `cognition` ← merged `effective.fields`, config hardcoded) vs `:115-125` (path B: `cognition` ← pure `persona_ir.cognition` via ratified codec `value_ir_to_primitive`, `chord/ir/types.py:123-134`). Dual Effective surfaces `PersonaEffectiveIR.fields` (types.py:534) vs `.persona_cognition` (:536) with no consistency mechanism.
- **Proposed action:** Tech lead ratifies path B as **the** cognition boundary (pure authored semantics, lossless for primitive-representable ValueIR, R-G codec as the single door); path A (`_persona_model_payload` and its `compile_chord_file` usage :148-167) is deprecated-by-contract with a recorded migration note, then retired in a later phase. Cross-carrier canonicalisation owner documented for `fields` vs `persona_cognition`.
- **Rule compliance:** M-S10 — no new structure (selects between two existing adapters). M-S9 — strengthens semantics (removes config-mislabelled-as-cognition). M-S8 — no rename; ownership proof supplied by this analysis.
- **Risk:** Path A consumers (CLI `compile_chord_file` flows) change payload semantics — requires contract-test update and a ruling on whether merged-form output must remain available transiently.

### MP-2 — Attach cognition via the two dormant runtime seams (provider-backend + executor injection)
- **Gap class:** Attachment (CG-AT-1, CG-AT-3, CG-AT-4; Provider CG-PV-1)
- **Evidence:** Dormant seams verified in M.3.0-C: (1) cognition `LLMClient` implementable as runtime `ProviderBackend` and registered through the existing hub (`providers/registry.py:57-67`, `register_llm_backend`-shaped); (2) `ScenaExecutor` constructor injection point; (3) `PersonaExecutor.execute` boundary already accepts `PersonaIR | PersonaEffectiveIR` (`persona_executor.py:106-110`) — the data path needs its source connected, not a new channel.
- **Proposed action:** (Design-only proposal for the tech lead to shape): wire authored cognition into executor-constructed PersonaIR (replacing the `cognition={}` synthesis at `scena_executor.py:736-753` / `cluster_executor.py:150-156` / `sutarti/engine/runtime/engine.py:1545-1554`) and/or bridge engine LLM clients into the provider registry so cognition usage becomes X.9-governed and audit-visible.
- **Rule compliance:** M-S10 — pure extension of existing seams; no `CognitionIR`, no `PlannerIR`, no new registry. M-S9 — adds semantics (authored cognition reaches execution); no removal.
- **Risk:** Changes execution behaviour of every chorus/assembly run (cognition fields become live) — sequencing and phasing must be ruled; interacts with determinism governance (G-D1–D5) and x8133-style hash stability: feeding real cognition into envelope hash inputs will change envelope hashes (governed digest refresh required, Q-M2.1-3 precedent).

### MP-3 — Stub-universe reconciliation
- **Gap class:** Ownership (CG-OW-2) · Typing (CG-TY-2)
- **Evidence:** `cognition/engine/__init__.py` — self-declared stub module (docstring :3-10), 34 `NotImplementedError` raise sites, same-named dataclasses (`PersonaModel` :22-29 etc.) shadowing canonical `engine/contracts.py:19-30`; `cognition/metadata/__init__.py:4-13` defines a naive `MetadataPropagationEngine` (plain dict-merge) shadowing the real metadata engine surface.
- **Proposed action:** Reconcile the shadow: either retire the stub module in favour of the canonical contracts module (re-pointing any imports), or convert it into a pure re-export facade. Record the 34 stub sites' disposition individually (retired vs wired).
- **Rule compliance:** M-S8 — no rename; retirement of a proven shadow (ownership proof: canonical carrier identified with live consumers, stub has none). M-S9 — no semantic change (stubs only raise). M-S10 — no new structure.
- **Risk:** Low; any test importing stub names must be re-pointed.

### MP-4 — Cognition CLI dead-surface retirement-or-wiring
- **Gap class:** Attachment (CG-AT-3)
- **Evidence:** `chorais/cli/cognition_commands.py`, `chorais/cli/cognition_integration.py`, `chord/cli_helpers/persona_resolver.py` import cognition but are themselves imported by nothing live; `chorais cognition` → `invalid choice` (empirical); `chorais/cli/main.py` has zero cognition references.
- **Proposed action:** Ruling required: **retire** the dead host modules (Batch M one-implementation precedent, `chorais/chord/` disposition) **or** wire the `cognition` subcommand into `chorais/cli/main.py`. Retirement is the lower-risk option; wiring expands runtime surface and needs its own design pass.
- **Rule compliance:** M-S8 — retirement backed by zero-consumer proof. M-S9 — no behaviour change (surfaces already unreachable). M-S10 — no new structure.
- **Risk:** Minimal for retirement; wiring option carries integration risk.

### MP-5 — Packaging fix: `cognition*` missing from installed packages
- **Gap class:** Attachment (CG-AT-3) · Runtime
- **Evidence:** `pyproject.toml:33-36` — `[tool.setuptools.packages.find] include = ["chord*", "chorais*", "sutarti*", "ensemble*"]` — `cognition*` is absent, so the declared console scripts `cognition` / `cognition-ui` (:30-31) fail with `ModuleNotFoundError` on installed distributions.
- **Proposed action:** Add `"cognition*"` to the packages.find include list. One-line packaging correction; enables the engine's own console scripts to function as declared.
- **Rule compliance:** M-S9 — no semantic change (packaging only). M-S8/M-S10 — n/a.
- **Risk:** Minimal. Note: expands what `pip install` ships — intentional (the scripts are already declared).

### MP-6 — Wire the hydration production caller (restore authored cognition to RuntimePersona)
- **Gap class:** Attachment (CG-AT-2, CG-AT-5) · Runtime (CG-RT-2)
- **Evidence:** `run_runtime_pipeline` (`chorais/cli/runtime_cli.py:318-322`) calls `RuntimeHydrationLayer(...).hydrate(effective_ir, hub)` **without** `persona_effective_ir` (:320), leaving the fully-implemented `hydrate_persona_effective` path (`hydration.py:724-749`) and `RuntimePersona` orphaned.
- **Proposed action:** Resolve the scena's persona dependency through the effective builder and pass `persona_effective_ir` at the prod call site; assert `RuntimePersona` presence and cognition coverage in a contract test; record the envelope-hash impact (digest refresh under the Q-M2.1-3 governed-refresh precedent) since `RuntimePersona` fields are hash inputs.
- **Rule compliance:** M-S9 — restores authored semantics (currently silently dropped at the seam). M-S10 — no new structure. M-S8 — no rename.
- **Risk:** Envelope hash changes for every persona-bearing scena (deterministic but different); requires governed digest refresh and XM8 re-pin, same precedent as M.2.1.

### MP-7 — Documentation truthing for cognition surfaces
- **Gap class:** Contract (CG-CO-2, CG-CO-4, CG-CO-6) · Provider (CG-PV-3)
- **Evidence:** 6 stale CCE doc headers, 15 skeleton docstrings (M.0 errata, corrected counts); ELEC contract classified "DESIGN"; provider docs aspirational (`m3-provider-authority-analysis.md` §8); stale implementation-status markers already ratified for correction (R-3).
- **Proposed action:** Defer to M.5 documentation-truthing tranche (M.0-established pattern: status-marker correction belongs to a doc-truthing pass, not an integration tranche). Record the inventory now so M.5 has a complete worklist.
- **Rule compliance:** all — documentation only.
- **Risk:** None.

### MP-8 — `runtime_orchestration/` disposition ruling (REQUESTED)
- **Gap class:** Runtime (CG-RT-4)
- **Evidence:** 45 modules, 11,347 LOC, 8 cloned 5-layer subsystem clusters (ROL/MES/DRE/EMM/ELE/ODE/OVC/OVC2), 1,662 green tests — **all detached** from the runtime; the behavioural surfaces are protocol simulators (route_to_subsystem records dicts, execute_cycle increments a counter, OVC hardcodes flags `True`); ledger/docs claim integrations the code contradicts.
- **Proposed action:** Tech lead rules one of: (a) **quarantine** — mark the tree future-facing/detached, exclude from integration claims until a wiring tranche exists; (b) **retire** — remove as dead surface (one-implementation principle); (c) **wire** — out of scope for M.3 by definition (would be a redesign tranche). Executor recommendation: (a), preserving the 1,662 green tests and the design investment while ending the ledger contradiction.
- **Rule compliance:** M-S8 — no rename; disposition only. M-S9 — no runtime change under (a). M-S10 — no new structure.
- **Risk:** None under (a); (b) removes a large test corpus (needs explicit ruling).

### MP-9 — Envelope zoo unification: DEFERRED
- **Gap class:** Contract (CG-CO-1)
- **Evidence:** ≥6 live envelope families (`NatosEnvelope`/`V2`, `ExecutionEnvelope`, `ScenaExecutionEnvelope`, `GovernanceEnvelopeIR`, `ProviderBindingEnvelopeV1`, cognition ECE `e2e_envelope/ece_builder.py`).
- **Proposed action:** **No action in M.3.** R-4 remains in force: no envelope grammar/contract creation before cognition integration and NATOS surface consolidation. Recorded in the deferred register.
- **Rule compliance:** preserves R-4; C-Q6 untouched.

### MP-10 — Cross-file collation silent-loss diagnostic
- **Gap class:** Ownership (CG-OW family; M.3.0-B ambiguity 3)
- **Evidence:** `chord/ir/builder.py:372-401` — cross-file collation is later-decl-wins **whole-dict**: a later persona/cluster declaration replaces the earlier one's `cognition` dict entirely (:383-388), silently dropping earlier authored cognition with no diagnostic (contrast: uses-conflicts ARE recorded). M-S9 tension: an authored→lowered transition silently accepts and discards stronger semantics.
- **Proposed action:** Add a diagnostic (BATCHK-DEP-style) when collation replaces a non-empty cognition/config dict with a different non-empty one — surfacing the loss without changing resolution semantics. The semantic question (merge vs replace) is explicitly **out of scope** for M.3 (it is a language-semantics change) and should be routed to a future governance review if the tech lead wants it.
- **Rule compliance:** M-S9 — diagnostic makes the degradation visible; does not change behaviour. M-S10 — no new structure. C-Q1 — n/a.
- **Risk:** Minimal; diagnostics only.

---

## 4. Sequencing Recommendation (for tech-lead approval — not executed)

If MP rulings are granted, the executor recommends this order (dependency-driven, each step independently verifiable):

1. **MP-5** (packaging one-liner — unblocks the engine's own CLI, zero semantic risk)
2. **MP-3** (stub reconciliation — cleans the shadow before any wiring touches the same modules)
3. **MP-1** (boundary ratification — determines which adapter MP-2/MP-6 must feed)
4. **MP-6** (hydration wiring — restores authored cognition to the runtime, pre-condition for MP-2)
5. **MP-2** (attachment seams — the actual integration, phased per tech-lead direction)
6. **MP-10** (collation diagnostic — independent, anytime)
7. **MP-4** (CLI ruling outcome — retirement or wiring)
8. **MP-7** (M.5 deferral recorded)
9. **MP-8 / MP-9** (rulings / deferrals, no execution)

MP-2 additionally requires a determinism-impact plan (envelope-hash refresh + XM8 re-pin) before execution, per the Q-M2.1-3 and Q-M2.1-5 precedents.

---

## 5. Governance Summary

- **No proposal in this document has been executed.** The mutation gate remains **CLOSED**.
- M-S10 is satisfied by construction for every actionable proposal: all work is extension/wiring/retirement of existing structures; **zero new IR types, registries, or contract families are proposed** (C-Q1 verdicts and AF-6 hold unchanged).
- Proposals requiring explicit tech-lead rulings beyond simple approval: **MP-1** (which boundary is canonical), **MP-2** (attachment shape and phasing), **MP-4** (retire vs wire), **MP-8** (orchestration disposition).
- MP-2/MP-6 carry envelope-hash/digest consequences that must follow the governed-refresh precedents (Q-M2.1-3, Q-M2.1-5) — flagged in both proposals.

---

*Prepared by Zed (GC) — Batch M executor. M.3.0 read-only phase; no code, grammar, IR, registry, or contract surface was modified in producing this document.*