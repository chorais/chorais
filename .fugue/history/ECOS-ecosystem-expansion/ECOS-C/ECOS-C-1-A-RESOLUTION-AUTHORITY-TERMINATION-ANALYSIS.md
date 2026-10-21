# ECOS-C:1:A — Resolution Authority & Termination Analysis

```text
Work unit:      ECOS-C:1:A (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  Resolution Authority & Termination Analysis
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification, Semantic Resolution Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** authority directive constraints verbatim — **no consolidation recommendation**; **no implementation recommendation**; **no RegistryHub designation** (RA-6 is answered as factual mediation coverage — which resolution flows pass through hub accessors and which do not — never as "the hub is, or ought to be, the authority"; exit expectation (c) remains an authority determination at tranche level). Read-only analysis work unit — no code, test, spec, grammar, or protected-area (`docs/design|architecture|adr`) writes; **C-R1** classification-first, no consolidation/unification/semantic-resolution implementation assumption recorded anywhere in this record; **C-R2** questions answered in the "what exists" frame before any "how combined" frame; **C-R3** Single Resolution used as interpretive lens only; **C-R4** surfaces classified before any implementation consideration; **C-R5** duplication lessons active throughout (apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines; multiple compositions ≠ multiple resolutions); **C-R6** ownership / authority / execution / resolution held as separate classification columns; **C-R7** the adopted C-2 successor input untouched and uncommissioned; **C-R8** FM-M1/M2/M3 trial status, no version-header alignment; **C-R9** P-S4–P-S8 re-adopted, none engaged by this read-only unit; routed-away estates observed as boundary evidence only, never absorbed (P-5/P-8 → DX Programme; P-6 + `VersionRegistry` surfaces → ECOS-E; Sutarti/distributed substrate non-goals; XM8 programme-close discipline unchanged); suite untouched (static survey — nothing executed, suite-green clause not exercised).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §10 R-1 stream + **APPROVED WITH AMENDMENTS** rulings C-R1…C-R6 (`DECOR.md` §Governance Rulings). Seed evidence: `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` (COMPLETE). Commissioning authority act: "In the light of the ECOS-C:1 evidence commision the following ECOS-C:1:A extra work unit …" (2026-10-20, session-log §6) with RA-1…RA-7 question set and three constraints. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; exit expectations (b) and (c) engaged by this record as evidence questions only (§3, §6). |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:1:A`, variant of `ECOS-C:1`. |
| **Evidence** | §4–§8 below. Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

ECOS-C:1:A answers the seven authority questions **RA-1…RA-7** on the begin, terminate, decide, precedence, trust, RegistryHub-mediation, and competition characteristics of capability resolution — raised "in the light of the ECOS-C:1 evidence" (authority directive, session-log §6). It classifies resolution behaviour; it commissions nothing and designates nothing.

**Definitions used:**

- **Authoritative resolution path** — an evidenced chain by which a capability request resolves to an authoritative outcome (entry, instance, or typed failure) under governed precedence and trust rules.
- **Authority handoff boundary** — an evidenced, governed point where resolution responsibility transfers between two named surfaces (e.g., hub accessors and the chord-stdlib scope).
- **Resolution termination surface** — the evidenced point at which resolution stops: a `RegistryEntry` (metadata level), an adapter instance (runtime-object level), or a typed failure.

**Question set (verbatim from the commissioning directive):**

- RA-1 How does capability resolution begin?
- RA-2 How does capability resolution terminate?
- RA-3 Which authority decides resolution outcomes?
- RA-4 Where are precedence decisions enforced?
- RA-5 Where are trust-boundary decisions enforced?
- RA-6 Does RegistryHub mediate every authoritative runtime resolution?
- RA-7 Do any competing authoritative resolution paths exist?

## 2. Method — Survey Performed (read-only, with locators)

1. **Hub retrieval-chain reads:** `execution/hub.py` L377–417 (`get_entry`), L419–463 (`_run_entry_enforcement_hooks`), L337–358 (`EvaluatorPipelineBlockedError`), L516–526 (`_enforce_entry_precedence`), L556–560 (`_enforce_entry_federation`), L1739–1770 (`_assert_entry_valid`, `_coerce_category`, `_canonical_category`, `_unwrap_adapter`), L1772–1847 (typed accessors), L560–564+ (`_run_canonical_evaluators_for_registry_entry` definition).
2. **Arbitration reads:** `execution/precedence_engine.py` L159+ (`PrecedenceArbitrationEngine`, `_CATEGORY_RANK`), `execution/runtime_evaluator_invocation.py` L1397–1401 (`_run_evaluators`) and L1894–1910 (`_run_precedence_arbitration`, `engine.arbitrate(signals=...)`); block-on-conflict sites: `hub.py` L2905–2909 (`_collect_boundary_diagnostics`), `execution/discovery.py` L2188–2192 (`_evaluate_discovery_precedence_authoritative`), `execution/compat/provider_registry_shim.py` L365–369 (`coerce_runtime_registry_hub`), `shim_lifecycle_bridge.py` L168–172 (`evaluate_shim_lifecycle_authoritative`).
3. **Evaluator-family reads:** `execution/evaluators/contract.py` L22–28 (`EvaluatorSeverity`), L34–42 (diagnostic domains X7G/X7S/X7P/X7F/X7CP/X7R), L45–52 (evaluator-name ↔ domain map); `evaluators/compatibility.py` L44+ (CompatibilityEvaluator, blocked lifecycle states); `evaluators/cache.py` L15–25 (`EvaluatorCacheStore`, `CacheScope`); `evaluators/behavioral.py` L116+ (replay validation matrix).
4. **Precedence/trust contract reads:** `registry_precedence_overlay_contract.py` L17–25 (six-layer `RegistryPrecedenceLayer`), L46–63 (deterministic immutable rule); `registry_security_gate_contract.py` L44–54 (8-stage `RegistryVerificationStage` incl. TRUST/PRECEDENCE/SHIM); `discovery_security_gate.py` L7–11 (no-throw metadata attach, hooks prepared for X.8), L538–542 (authoritative gate entry), L808–818 / L831–841 / L855–865 (source-type trust defaults), L876–945 (merge/attach); `discovery.py` L854–856, L2113 (static-over-discovered builder rule).
5. **Non-hub surface traces:** `execution/node_executor.py` L86–90 (`registry.get_backend`), `execution/factory.py` L21–43 (`ExecutionEngineFactory.create` sync/mock), `execution/registry.py` L125–135 (legacy `ProviderRegistry` ABC), `execution/compat/provider_registry_shim.py` L113+ / L145–149 (official shim bridge), `shim_lifecycle_bridge.py` L168–172; `chord/stdlib/loader.py` L645 / L1764 (`StdlibRegistry` / `StandardLibrary`), L379–451 (load-order + shadowing), L391–420 (namespace reservation); `cli/registry_loader.py` L161–189 (`load()` primary stdlib path, `_load_via_hub` fallback); `cli/runtime_cli.py` L177–187 (`_CliScenaRegistry`) and L230–234 (consumer `_load_effective_ir_parts` → `EffectiveIRBuilder(...).build_scena_effective_ir(...)`); `runtime/governance_profile_resolver.py` L161 (`DefaultGovernanceProfileResolver`).
6. **Language/anchor traces:** `single resolver|resolver path` — `runtime/chorus_executor.py` L14–18 ("member resolution through the single resolver path, the authoritative orchestrator pipeline"), `cli/cognition_integration.py` L108–120 ("Actor resolution still falls back to the stdlib scope inside the single resolver path when the hub does not carry the requested actor"); negative grep `stdlib scope|fallback.*stdlib` across `chorais/chorais/runtime/*.py` (no matches — recorded as evidence boundary, §5 HB-1).
7. **Documentary contracts:** `docs/registry-contract.md` §4.1 (six-form reference grammar: short / namespaced / `workspace:` / `plugin:` / `stdlib:` / `path:`), §4.2 L163–172 (unschemed hub→workspace→plugin→stdlib order, "callers must not implement their own tie-breaking"), §6.1 L219–227 (CLI `--persona`/`--cluster` grammar binding).
8. **Production-caller greps (hub accessors):** `runtime/hydration.py` L872–874, L918–920; `runtime/persona_executor.py` L440–442; `runtime/scena_executor.py` L420–423, L712–714; `execution/runtime_replay.py` L658–660; `scena/execution_envelope.py` L1294–1298; `runtime/scena_persona_builder.py` L92–106 (chord→runtime derivation chain).

## 3. Recorded Baseline Expectations (verbatim basis)

> "ECOS-C should optimise for Single Resolution, not Single Registry. … The objective is to understand whether authoritative semantic resolution occurs through a coherent, evidence-backed resolution model, regardless of how many supporting structures participate in that process." — Authority Context, session-log §5 (FM-M3 first live trial, 2026-10-20).

> Hub recorded as "INFERRED as the de-facto authoritative resolution composition from: per-category aggregation + immutability + evaluator pipeline + precedence diagnostics; the inference and its basis are recorded, the authority designation itself is an ECOS-C exit-expectation question (c) and is not adjudicated here." — `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` §F1.

> Exit (b): "One deterministic resolution model demonstrated across the unified registry surfaces — no competing authoritative resolution paths (Single Resolution)." — `DECOR.md` §Exit Expectations.

> Exit (c): "RegistryHub evidenced as the definitive local registry entrypoint." — `DECOR.md` §Exit Expectations.

Exit expectations (b) and (c) are engaged by this record **as evidence questions only** (RA-7 and RA-6 respectively); both remain tranche-closure determinations for authority.

## 4. Findings — RA-1 … RA-7

### 4.1 Resolution-flow classification table (C-R6 columns)

| # | Surface | Locator | Ownership | Authority role | Execution | Resolution role |
|---|---|---|---|---|---|---|
| 1 | Reference grammar (6 forms) | `docs/registry-contract.md` §4.1, §6.1 L219–227 | docs (protected area) | Binding contract for CLI reference forms | Documentary | Defines where resolution begins for CLI inputs |
| 2 | Hub accessors / `get_entry` | `execution/hub.py` L377–417, L1762–1765, L1747–1760 | `chorais/execution/` | Composition + enforcement choke point | EXECUTED | Begin/termination composition for runtime capability resolution |
| 3 | Category registries (9 core + ingress/governors) | `execution/hub.py` L264–278 | per-category (`chorais/registry/` substrate, `base_registry.py` L97–120) | Entry-existence supply | EXECUTED | Entry-level resolution |
| 4 | X.8.2 evaluator pipeline | invoked from `get_entry`; `evaluators/contract.py` L22–52 | `chorais/execution/evaluators/` | Validation signal production (severity INFO/WARN/ERROR/BLOCK) | EXECUTED | Validation stage |
| 5 | `PrecedenceArbitrationEngine` (X.8.6.5) | `execution/precedence_engine.py` L159+ | `chorais/execution/` | Arbitrates evaluator signals; block on conflict | EXECUTED | Arbitration authority for evaluator signals |
| 6 | X.9 enforcement hooks | `execution/hub.py` L419–463 | `chorais/execution/` (hub choke point) | Gate: governance schema, governance metadata, protected-core identity, precedence policy, shim lifecycle, federation trust | EXECUTED | Gate stage before termination |
| 7 | Typed accessors + `_unwrap_adapter` | `execution/hub.py` L1767–1847 | `chorais/execution/` | Metadata→instance termination | EXECUTED | Termination surfaces |
| 8 | Legacy engine path | `execution/node_executor.py` L86–90; `execution/factory.py` L21–43; `execution/registry.py` L125–135; `execution/compat/provider_registry_shim.py` L113+, L145–149 | `chorais/execution/` + `chorais/execution/compat/` | Deprecated-by-contract backend resolution, shim-bridged into hub semantics | EXECUTED | Non-hub backend resolution (legacy) |
| 9 | Chord stdlib authority | `chord/stdlib/loader.py` L645, L1764; L379–451 | `chord/stdlib/` | Chord-domain identity resolution (`namespace.Name@version`) | EXECUTED | Sibling-domain authority; documented fallback target (HB-1) |
| 10 | CLI `RegistryLoader` | `cli/registry_loader.py` L161–189 | `chorais/cli/` | CLI load composition: stdlib primary, hub supplementary | EXECUTED | CLI begin composition (non-hub primary) |
| 11 | `_CliScenaRegistry` | `cli/runtime_cli.py` L177–187; consumer L230–234 | `chorais/cli/` | Minimal scena→chorus resolution for `EffectiveIRBuilder` | EXECUTED | CLI-local resolution surface |
| 12 | Governance-profile resolver | `runtime/governance_profile_resolver.py` L161 | `chorais/runtime/` | Governance-domain profile resolution | EXECUTED (domain-peripheral) | Separate domain — classified, not conflated with capability resolution (boundary note, §6 OBS-5) |

### 4.2 RA-1 — How does capability resolution begin?

**Runtime begin (KNOWN).** All evidenced runtime capability-resolution callers begin at hub accessors, which funnel into `get_entry` (`execution/hub.py` L377–417): category canonicalization (`_canonical_category` L1762–1765, `_coerce_category` L1747–1760) → `get_registry(...)` → `registry.get_entry(name)` (fallback `registry.get` + `construct_registry_entry` for plugin-injected registries, L395–406) → `_assert_entry_valid` (L1739–1745) → `_run_canonical_evaluators_for_registry_entry` (X.8.2 pipeline; definition L560+) → `_run_entry_enforcement_hooks` (L419–463). Production begin sites: `runtime/hydration.py` L872–874 (`_hydrate_providers` → `hub.get_provider`), L918–920 (`_hydrate_persona` → `hub.get_persona`); `runtime/persona_executor.py` L440–442 (`_registry_hub.get_provider`); `runtime/scena_executor.py` L420–423 (`get_scena` + direct `get_registry("scenas").get_entry`), L712–714 (`get_pipe`); `execution/runtime_replay.py` L658–660 (`get_entry("scenas", run_id)`); `scena/execution_envelope.py` L1294–1298 (`_safe_get_entry`).

**Documentary begin (KNOWN).** For CLI inputs, resolution begins at the reference grammar — six forms (short, namespaced, `workspace:`, `plugin:`, `stdlib:`, `path:`) in `docs/registry-contract.md` §4.1, bound to CLI `--persona`/`--cluster` at §6.1 L219–227.

**Evidenced non-hub begins (KNOWN).** Four surfaces begin resolution outside hub accessors: the legacy engine factory (`ExecutionEngineFactory.create`, `execution/factory.py` L21–43, called from `execution/node_executor.py` L86–90); the CLI `RegistryLoader.load()` primary stdlib path (`cli/registry_loader.py` L161–178); the CLI-effective-IR build (`_CliScenaRegistry`, `cli/runtime_cli.py` L230–234); and the chord-domain stdlib load (`StandardLibrary.load_all`, `chord/stdlib/loader.py` L1764).

**Answer RA-1 — KNOWN:** capability resolution begins at the documentary reference grammar (CLI inputs) and at hub accessors funnelling into `get_entry` (runtime capability resolution); four evidenced surfaces begin resolution outside hub accessors (§4.1 rows 8–11). No hidden begin point was located.

### 4.3 RA-2 — How does capability resolution terminate?

**Success terminations (KNOWN), two levels.** (i) Metadata level: `get_entry` returns a `RegistryEntry` after evaluators and hooks pass (`execution/hub.py` L377–417). (ii) Runtime-object level: typed accessors `get_provider` / `get_memory_backend` / `get_safety_pipeline` / `get_persona` / `get_cluster` / `get_pipe` (L1772–1847) terminate at `_unwrap_adapter(entry, registry.get(name))` (L1767–1770: the entry's `adapter_config` adapter, falling back to `registry.get`), yielding an adapter instance.

**Failure terminations (KNOWN), typed.** `ProviderNotFoundError`-family exceptions per accessor (L1779–1847); `EvaluatorPipelineBlockedError` (L337–358) from the X.8.2 pipeline; `PermissionError` family from X.9 hooks (hooks L450–453; governance schema/metadata L470–474; protected-core identity mismatch L499–514; non-authoritative precedence policy L523–526; shim lifecycle L546–552; federation untrusted L559–560); `PrecedenceError` on ambiguity per the `PrecedenceResolver` protocol (`canonical_registry_contract.py` L643–653).

**Answer RA-2 — KNOWN:** success terminates at a `RegistryEntry` (metadata) or an adapter instance (runtime object) via `_unwrap_adapter`; failure terminates through typed exceptions (`NotFound` family, `EvaluatorPipelineBlockedError`, `PermissionError` family from X.9 hooks, `PrecedenceError`). Every evidenced termination is typed — no silent fallback termination was located in the hub chain.

### 4.4 RA-3 — Which authority decides resolution outcomes?

**Layered decision chain (KNOWN).** No single decision point is evidenced; the chain is:

1. **Entry existence** — the category registry supplies whether the name resolves (`get_registry(...).get_entry(name)`, `execution/hub.py` L395–406).
2. **Validation signals** — the X.8.2 evaluator pipeline produces diagnostics with severities INFO/WARN/ERROR/BLOCK (`evaluators/contract.py` L22–28) across domains X7G governance / X7S security / X7P precedence / X7F federation / X7CP compatibility / X7R replay (L34–42; evaluator-name map L45–52).
3. **Arbitration** — `PrecedenceArbitrationEngine` (X.8.6.5, `execution/precedence_engine.py` L159+) arbitrates evaluator signals by category rank `_CATEGORY_RANK` governance 0 > security 1 > precedence 2 > federation 3 > performance 4 > diagnostic 5 > compatibility 6; invoked **inside the get_entry pipeline** via `_run_precedence_arbitration` (`execution/runtime_evaluator_invocation.py` L1894–1910, `engine.arbitrate(signals=...)` after `_run_evaluators` L1397–1401) — block-on-conflict is the documented posture at every invocation site (`hub.py` L2905–2909 "Authoritative precedence check: block on conflict"; `discovery.py` L2188–2192; `execution/compat/provider_registry_shim.py` L365–369; `shim_lifecycle_bridge.py` L168–172).
4. **Hook gates** — `_run_entry_enforcement_hooks` (hub.py L419–463) applies the X.9 gate set (§4.3 failure list).
5. **Termination unwrap** — `_unwrap_adapter` (L1767–1770) selects the adapter instance.

**Intra-pipeline ordering caveat.** The evidenced order is evaluators-then-arbitration-then-hooks; the canonical ordering *among* individual evaluators within the X.8.2 pipeline (beyond arbitration-last) is not separately evidenced in this work unit → **U-C1A-1** (§7).

**Answer RA-3 — KNOWN:** resolution outcomes are decided by a layered chain — category-registry existence → X.8.2 evaluator signals → X.8.6.5 `PrecedenceArbitrationEngine` arbitration (block-on-conflict, inside the get_entry pipeline) → X.9 hook gates → accessor unwrap. The arbitration engine is the evidenced block-on-conflict authority for evaluator signals; no single-point decision authority is evidenced.

### 4.5 RA-4 — Where are precedence decisions enforced?

**Hub gate (KNOWN).** `_enforce_entry_precedence` (`execution/hub.py` L516–526) blocks entries whose `precedence_policy` is not `authoritative`; ungoverned artefacts are admissible without a contract.

**Arbitration sites (KNOWN).** Five invocation sites enforce block-on-conflict arbitration: `runtime_evaluator_invocation.py` L1894–1910 (inside the get_entry pipeline); `hub.py` L2905–2909 (`_collect_boundary_diagnostics`); `discovery.py` L2188–2192 (`_evaluate_discovery_precedence_authoritative`, build-time per category bucket); `execution/compat/provider_registry_shim.py` L365–369 (`coerce_runtime_registry_hub`); `shim_lifecycle_bridge.py` L168–172 (`evaluate_shim_lifecycle_authoritative`).

**Deterministic layer contract (KNOWN).** `RegistryPrecedenceLayer` defines a six-layer canonical hierarchy with a deterministic immutable rule (`registry_precedence_overlay_contract.py` L17–25, L46–63); the builder enforces static-over-discovered (`discovery.py` L854–856, L2113).

**Documentary rule (KNOWN).** `docs/registry-contract.md` §4.2 L163–172 records the unschemed order hub→workspace→plugin→stdlib and states "callers must not implement their own tie-breaking". **Granularity note (recorded, C-R5 discipline):** §4.2 states a 4-layer coarse order while `RegistryPrecedenceLayer` enumerates 6 layers — same direction (hub first, stdlib last), differing granularity; recorded as a granularity difference, not a conflict.

**Chord-domain precedence (KNOWN).** Load-order and shadowing semantics govern chord-domain resolution (`chord/stdlib/loader.py` L379–451) — a separate, domain-local precedence mechanism.

**Answer RA-4 — KNOWN:** precedence is enforced at the hub gate (`_enforce_entry_precedence`), at five arbitration invocation sites (block-on-conflict), by the deterministic six-layer `RegistryPrecedenceLayer` contract with static-over-discovered builder rule, by the documentary no-self-tie-breaking rule, and — in the chord domain — by load-order/shadowing semantics. No caller-side tie-breaking mechanism was located.

### 4.6 RA-5 — Where are trust-boundary decisions enforced?

**Theatre 1 — loader/discovery boundary (KNOWN).** `discovery_security_gate.py` "Never throws on security violations… Attaches DiscoverySecurityMetadata… Prepares authoritative enforcement hooks for X.8" (L7–11); authoritative entry `run_loader_discovery_security_gate_authoritative` (L538–542). Source-type trust defaults: shim→GUEST (L808–818), stdlib→TRUSTED ("signature verification is a build-time concern", L831–841), plugin→AUTHORIZED ("rejected at evaluation time but accepted in shadow mode", L855–865); metadata merged/attached at L876–945. Trust decisions at this theatre are recorded as metadata and deferred to X.8 enforcement — the boundary itself does not throw.

**Theatre 2 — runtime retrieval (KNOWN).** `_enforce_entry_federation` (`execution/hub.py` L556–560) raises `PermissionError` for untrusted federation; the X.8.3 security gate is a named stage in the 8-stage `RegistryVerificationStage` contract (TRUST/PRECEDENCE/SHIM among them, `registry_security_gate_contract.py` L44–54).

**Chord-domain namespace protection (KNOWN).** stdlib/plugin/workspace namespace reservation (`chord/stdlib/loader.py` L391–420) — domain-local trust-flavoured protection, separate from the hub theatres.

**Answer RA-5 — KNOWN:** trust-boundary decisions are enforced in two theatres — the loader/discovery boundary (no-throw metadata attach, hooks prepared for X.8; GUEST/TRUSTED/AUTHORIZED defaults by source type) and runtime retrieval (federation gate + X.8.3 stage of `RegistryVerificationStage`) — plus chord-domain namespace reservation as a separate domain-local mechanism.

### 4.7 RA-6 — Does RegistryHub mediate every authoritative runtime resolution?

**Factual mediation-coverage answer.** This is answered as coverage evidence only; no designation is made (authority constraint; exit expectation (c) remains authority's determination).

**Hub-mediated composition (KNOWN).** The evidenced runtime capability-resolution composition funnels through hub accessors: provider hydration (`runtime/hydration.py` L872–874), persona hydration and execution (`runtime/hydration.py` L918–920; `runtime/persona_executor.py` L440–442), scena/pipe execution (`runtime/scena_executor.py` L420–423, L712–714), replay (`execution/runtime_replay.py` L658–660), and execution-envelope entry retrieval (`scena/execution_envelope.py` L1294–1298).

**Evidenced non-hub authoritative surfaces (KNOWN), four:**

1. **Legacy engine backend path** — `NodeExecutor.execute_node` resolves backends via `registry.get_backend` (`execution/node_executor.py` L86–90) through `ExecutionEngineFactory.create` sync/mock (`execution/factory.py` L21–43); the legacy `ProviderRegistry` ABC (`execution/registry.py` L125–135) is deprecated-by-contract and bridged by the official shim (`execution/compat/provider_registry_shim.py` L113+, get L145–149) into hub semantics.
2. **Chord stdlib domain** — `StdlibRegistry`/`StandardLibrary` (`chord/stdlib/loader.py` L645, L1764) resolves chord-domain personas/clusters by `namespace.Name@version`; this is sibling-domain authority over chord identities, not a runtime payload-registry competitor.
3. **CLI RegistryLoader primary path** — `RegistryLoader.load()` (`cli/registry_loader.py` L161–178) resolves primarily through `StandardLibrary.load_all` → `StdlibRegistry` (stdlib + plugins + workspace); the hub is supplementary ("Also try to load via hub for additional entries", optional) and `_load_via_hub` (L180–189) is the fallback when the stdlib path is missing.
4. **`_CliScenaRegistry`** — minimal registry contract for `EffectiveIRBuilder` scena→chorus resolution (`cli/runtime_cli.py` L177–187); consumer confirmed: `_load_effective_ir_parts` constructs it and feeds `EffectiveIRBuilder(file_ir).build_scena_effective_ir(...)` (L230–234).

**Domain-peripheral resolver (classified, not conflated).** `DefaultGovernanceProfileResolver` (`runtime/governance_profile_resolver.py` L161) resolves governance profiles — a governance-domain concern, peripheral to capability resolution; recorded for completeness, excluded from the mediation-coverage count.

**Answer RA-6 — KNOWN (factual):** no. RegistryHub mediates the evidenced runtime capability-resolution composition, but four evidenced surfaces resolve authoritative content outside hub accessors (legacy engine backend path; chord stdlib domain; CLI RegistryLoader primary path; `_CliScenaRegistry`). Mediation coverage is broad but not total. Whether the hub is the definitive local registry entrypoint is exit expectation (c) and rests with authority; no designation is made here.

### 4.8 RA-7 — Do any competing authoritative resolution paths exist?

**C-R5 test applied to every apparent multiple (KNOWN, negative evidence).** Each candidate was tested and resolved as governed, not competing:

1. **Legacy path vs hub** — the legacy `ProviderRegistry` surface is deprecated-by-contract with an official shim bridging it into hub semantics (`execution/compat/provider_registry_shim.py` L113+, L365–369; `execution/registry.py` L125–135); resolution: governed deprecation (AO-5 assimilation-not-adaptation posture), not competition.
2. **Chord stdlib vs hub personas** — load-time chord artifacts (`StdlibRegistry`) vs runtime payload registries (hub categories) with a documented fallback handoff (HB-1 below); resolution: composition with governed handoff, not competition.
3. **Chord→runtime persona/cluster flow** — context derivation goes through `canonical_scena_from_file_ir` (single authoritative chain, S7 bypass-removal posture; `runtime/scena_persona_builder.py` L92–106); the execution spine re-derives and surfaces the same failure class. Resolution: one authoritative derivation chain.
4. **"Single resolver path" language** — `runtime/chorus_executor.py` L14–18 names "the single resolver path, the authoritative orchestrator pipeline"; `cli/cognition_integration.py` L108–120 describes the hub→stdlib fallback as operating "inside the single resolver path". The phrase is recorded as language evidence; interpreting it as the resolution-model anchor is authority interpretation (C-R1/C-R3), not a finding of this record.

**Confidence bounds.** The negative finding is bounded by: **U-C1A-2** (the documented hub→stdlib actor fallback is evidenced at docstring level; a runtime enforcement site was not located — negative grep `stdlib scope|fallback.*stdlib` across `chorais/chorais/runtime/*.py` returned no matches) and carried census unknown **U-C1-1** (legacy-vs-hub production usage share).

**Answer RA-7 — KNOWN (negative evidence, bounded):** no competing authoritative resolution path is evidenced. Every apparent multiple tested under C-R5 resolved as governed handoff, deprecation-with-shim, or shadow-mode acceptance. Exit expectation (b) evidence is thereby recorded at work-unit level; the tranche-level determination remains authority's.

## 5. Authority Handoff Boundaries (evidenced)

| ID | Boundary | Locator | Character |
|---|---|---|---|
| HB-1 | chord-stdlib ↔ hub (actor fallback) | `cli/cognition_integration.py` L108–120 — "Actor resolution still falls back to the stdlib scope inside the single resolver path when the hub does not carry the requested actor" | **Documented handoff** — docstring-level evidence; the runtime enforcement site was not located (negative grep `stdlib scope|fallback.*stdlib` across `chorais/chorais/runtime/*.py`: no matches) → bounded by **U-C1A-2** |
| HB-2 | legacy-shim ↔ hub (coercion) | `execution/compat/provider_registry_shim.py` L365–369 — `coerce_runtime_registry_hub`, block on conflict | **Governed bridge** — legacy surface coerced into hub semantics; block-on-conflict rather than silent adaptation |
| HB-3 | CLI loader ↔ hub (supplementary) | `cli/registry_loader.py` L161–189 — stdlib primary, hub supplementary, `_load_via_hub` fallback | **Composition handoff** — hub participation in CLI load is explicitly supplementary/fallback |

## 6. Observations (classification only — no recommendation, no designation)

- **OBS-1 (KNOWN).** The evidenced runtime capability-resolution composition is hub-funnelled: every production runtime caller located begins at hub accessors (§4.2). Classification: composition point for runtime capability resolution.
- **OBS-2 (KNOWN).** Four evidenced surfaces resolve authoritative content outside hub accessors, classified as: legacy-deprecated-with-shim (row 8), sibling-domain authority (row 9), CLI composition layer (rows 10–11). None is classified as a competing authoritative capability-resolution path under C-R5 tests (§4.8).
- **OBS-3 (KNOWN).** Exit-expectation posture at work-unit level: exit (b) — no competing authoritative resolution path evidenced (RA-7); exit (c) — hub mediation coverage is broad but not total (RA-6). Both remain tranche-closure determinations for authority; this record neither demonstrates nor forecloses them.
- **OBS-4 (KNOWN).** The "single resolver path" phrase appears at `runtime/chorus_executor.py` L14–18 and `cli/cognition_integration.py` L108–120 as naming for the authoritative orchestrator pipeline; recorded as language evidence only.
- **OBS-5 (boundary).** Governance-profile resolution (`runtime/governance_profile_resolver.py` L161) is classified as governance-domain and peripheral to capability resolution; it is not counted in mediation coverage and is not absorbed into any unification question.
- **OBS-6 (routed-away boundaries, flagged not absorbed).** P-5/P-8 remain routed to the DX Programme; P-6 and the `VersionRegistry` surfaces (e.g., natos L502, distributed schema L73) remain at the ECOS-E boundary; Sutarti projection, XM8 ownership, and distributed-substrate work remain non-goals; ADR-RX-01 remains in force. None of these estates is affected by any finding above.

## 7. Unknowns

| ID | Unknown | Evidence boundary |
|---|---|---|
| U-C1A-1 | Canonical intra-pipeline ordering of individual X.8.2 evaluators (beyond the evidenced evaluators → arbitration → hooks sequence) | Not separately evidenced in this work unit; the evaluator-family set itself is KNOWN (`evaluators/contract.py` L45–52) |
| U-C1A-2 | Runtime enforcement site of the documented hub→stdlib actor fallback (HB-1) | Evidence exists at docstring level only (`cli/cognition_integration.py` L108–120); negative grep across `chorais/chorais/runtime/*.py` found no `stdlib scope|fallback.*stdlib` match — the mechanism, if present, was not located |
| U-C1-1 (carried) | Legacy-vs-hub production usage share | Carried unchanged from `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` §U |

## 8. Consistency Verification

| # | Claim | Primary locator | Cross-check | Result |
|---|---|---|---|---|
| 1 | `get_entry` chain (canonicalize → registry → assert → evaluators → hooks) | `execution/hub.py` L377–417 | Caller sites §4.2 (6 production callers) | PASS |
| 2 | Two-level success termination | `hub.py` L377–417 (entry) + L1767–1847 (unwrap/accessors) | `_unwrap_adapter` fallback logic L1767–1770 | PASS |
| 3 | Typed failure terminations | `hub.py` L337–358, L419–463, L1779–1847; `canonical_registry_contract.py` L643–653 | X.9 hook families listed L450–560 | PASS |
| 4 | Arbitration inside get_entry pipeline | `runtime_evaluator_invocation.py` L1397–1401 → L1894–1910 | Block-on-conflict sites §4.5 (4 further sites) | PASS |
| 5 | `_CATEGORY_RANK` order | `execution/precedence_engine.py` L159+ | Arbitration invocation signature `arbitrate(signals=...)` L1894–1910 | PASS |
| 6 | Six-layer precedence contract + deterministic rule | `registry_precedence_overlay_contract.py` L17–25, L46–63 | Documentary §4.2 granularity note (4 vs 6 layers, same direction) | PASS (difference recorded, not a conflict) |
| 7 | Trust defaults by source type | `discovery_security_gate.py` L808–818, L831–841, L855–865 | No-throw + X.8 hook preparation L7–11, L538–542 | PASS |
| 8 | Federation gate at runtime retrieval | `execution/hub.py` L556–560 | 8-stage `RegistryVerificationStage` `registry_security_gate_contract.py` L44–54 | PASS |
| 9 | Non-hub surfaces (4) + peripheral resolver (1) | §4.1 rows 8–12 (locators per row) | C-R5 tests §4.8 — all governed | PASS |
| 10 | HB-1 evidence boundary | `cli/cognition_integration.py` L108–120; negative grep `runtime/*.py` | U-C1A-2 recorded — no overclaim | PASS |
| 11 | Constraints honored (no consolidation / no implementation / no designation language in findings) | Full-record wording audit (this §8 row) | §4/§5/§6 checked — classification vocabulary only | PASS |

## 9. Reconciliation

**PENDING** — disposition occurs at tranche reconciliation (DECOR-ECOS.3). No reconciliation claim is made in this record.