# Batch M / M.2.0 — Semantic Ownership Map (Deliverable B)

- **Phase:** M.2.0 — IR State-of-the-Union, Canonicality & Semantic Ownership Analysis
- **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Mutation policy:** READ-ONLY ANALYSIS (as written). **M.2.0 CLOSED — ratified 2026-09-28 (§0 Ratification Overlay); M.2.1 mutations EXECUTED 2026-09-28.** No ownership is *changed* by this map; M.2.1 ownership-relevant rulings are recorded in the overlay. **Name note (M.2.1 §14.11):** `EffectiveAssemblyIR` was renamed `AssemblyEffectiveIR` in code after this analysis — pre-execution references below retain the historical name.
- **Companion documents:** `state-of-the-union.md` · `canonicality-matrix.md` · `round-trip-seams.md`.

---

## 0. Ratification Overlay (2026-09-28 — Tech Lead)

M.2.0 accepted; the domain maps below remain the evidentiary record. Ratified ownership rulings applied to them (full record: session log §14.4):

| Domain | Ratified outcome (2026-09-28) |
|---|---|
| PERSONA / ASSEMBLY (§2, §3) | **AF-1:** types.py family = primary source of IR truth. **R-B:** pipeline_v2 twins renamed `PersonaResolutionRecord` / `AssemblyLoweringBundle` (zero production consumers confirmed) |
| ASSEMBLY (§3) | **R-D:** `ChorusEffectiveIR` stop-computing authorised (unless a real consumer is discovered); `EffectiveAssemblyIR` → `AssemblyEffectiveIR` rename authorised. NC-3 `NormalizedGraph` rename deferred |
| PROVIDER (§4) | **AF-5:** most fragmented domain accepted; no broad provider redesign. **R-E scoped subset:** merge `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1`; retire R3; record R1 deprecation; **DELETE** dead `executable_plan.provider_registry` field (deletion over wiring). Backend/capability/selection/cognition-provider unification explicitly deferred |
| RUNTIME (§5) | **AF-3:** two-chain split = recognised architectural concern. **AF-4 / R-C:** on_error → always = correctness defect; repair authorised (mapping-table + contract tests). **M-S9** now in force |
| HYDRATION (§6) | Unchanged — `RuntimeHydrationLayer` ownership stands; widest-seam finding stands (AF-2 context) |
| EFFECTIVE (§7) | **AF-2:** Derived, Load-bearing, Non-canonical ratified; derived-resolution layer; never promoted to canonical; never treated as cache or disposable |
| PROVENANCE (§8) | **AF-6:** no ProvenanceIR (C-Q1 verdict unchanged). `ValueIR.provenance` → Literal typing authorised (R-G); derived provenance tagging authorised (R-G) |
| COGNITION (§9) | **AF-6:** cognition owns no IR; no CognitionIR. **R-G:** `Mapping[str, Any]` ratified as the cognition-engine boundary contract; `PersonaModel` typing NOT tightened during M.2.1; `_value_ir_to_primitive` to be re-homed to a non-private ownership surface |

**Standing rules in force:** M-S8 · **M-S9 (No Silent Semantic Degradation — new)** · C-Q6. No new IR types; no canonicality reassignments; no provider-authority redesign; no cognition-IR creation.

---

## 1. How to Read This Map

For each semantic domain we record:

- **Owner** — the surface that holds the authoritative truth for the domain's semantics.
- **Copied By** — surfaces that restate/re-derive the domain's data (adapters, mirrors, projections).
- **Consumed By** — surfaces that read the domain's data downstream.
- **Ownership verdict** — `OWNED` (single clear owner), `SPLIT` (truth fragmented across surfaces), `AMBIGUOUS` (no demonstrable owner), or `ORPHANED` (produced but never consumed).

Where ownership is SPLIT or AMBIGUOUS, the individual fragment owners are listed and the ambiguity is entered in the domain's ambiguity register and the cross-domain register (§10).

---

## 2. Domain: PERSONA

**Owned truth:** authored persona declaration + file-level declarations + stdlib/registry defaults at resolution time.

| Layer | Surface | Location | Role |
|---|---|---|---|
| Authored | `PersonaIR` | chord/ir/types.py:443–466 | **OWNER** — grammar-facing persona truth (Batch K 7-surface contract: cognition/config/overrides/imports/inheritance/visibility/capabilities + K.1 identity/governance/compatibility/profile). Docstring L445–452: deliberately no `uses` field |
| Resolution | `EffectiveIRBuilder.build_effective_persona` | chord/ir/effective_builder.py:2188–2192 | **OWNER** of resolution semantics (merges cognition+config into `fields`; tags derived provenance) |
| Resolution (2nd) | `build_effective_persona_with_inheritance` | chord/ir/inheritance.py:154–254 | Test-only producer, degraded shape — produces PersonaEffectiveIR with **no profile_refs** |
| Effective | `PersonaEffectiveIR` | types.py:487–514 | Derived carrier |
| Runtime | `RuntimePersona` | chorais/runtime/hydration.py:196–292 | Hydrated runtime form (`overrides["_conflicts"]` never hydrated) |
| Engine | `PersonaModel` | cognition/engine/contracts.py:19–30 | Engine boundary contract (typed `Mapping[str, Any]`) |

**Copied By:** `PersonaIR` (pipeline_v2/assembly_lowering.py:31–53) — same-name shadow, H.1 metadata record, zero production consumers.
**Consumed By:** hydration layer (`RuntimeHydrationLayer`), cognition chord_adapter (`materialize_persona_ir`, registry/resolve.py:281/285).

**Ownership verdict: OWNED** (types.py PersonaIR + effective_builder resolution).
**Shadow finding:** the pipeline_v2 twin has **no production consumers** (3 test files only: tests/test_assembly_h1_lowering.py:7–17, test_assembly_h2_persona_semantics.py:26–35, test_defaults_registry_h2_integration.py:424–434/451–461) and **no pins/goldens/exports** (xm8 manifest contains zero pipeline_v2 entries). Rename under M-S8 is low-risk — see M.2.1 P1.

**Ambiguity register (Persona):**

| # | Ambiguity | Evidence |
|---|---|---|
| P-A1 | Dual Effective producers with divergent output | effective_builder.py:2188 (production) vs inheritance.py:154–254 (test-only, drops profile_refs) |
| P-A2 | `_conflicts` synthetic surface: produced in MapIR, transported in Effective, **dropped at hydration** | hydration docstring hydration.py:203–207; seam S5 |
| P-A3 | `merge_cognition_and_config` (hydration.py:1292–1323) **silently re-authors** derived entries — provenance discipline breach | see §9 |

---

## 3. Domain: ASSEMBLY

**Owned truth:** authored assembly declaration (`AssemblyIR`) + graph normalisation (`NormalizedGraph`).

| Layer | Surface | Location | Role |
|---|---|---|---|
| Authored | `AssemblyIR` | chord/ir/types.py:414–440 | **OWNER** — 23-field grammar-facing assembly IR incl. H.3.3 merge reporting |
| Normalised | `EffectiveAssemblyIR` → `NormalizedGraph` | types.py:536–562 / 565–572 | Derived graph forms |
| Runtime | assembly_executor (isinstance graph dispatch) | chorais/runtime/assembly_executor.py:15,217,532 | Consumes chord-IR `NormalizedGraph` |
| Shadow | `NormalizedGraph` (local class) | chorais/runtime/scena_executor.py:121 | Own definition + own export — **same name, different class** |
| Shadow | `AssemblyIR` (twin) | pipeline_v2/assembly_lowering.py:84–102 | Lowering bundle (personas+scenas+defaults); zero production consumers |

**Consumed By:** emitter (`chord/emitter/common.py:366,605` — accepts GraphIR | NormalizedGraph), normalizer, assembly_executor, sync_engine/event_router/error_router (docstring-level references).

**Ownership verdict: OWNED** (types.py AssemblyIR) **with a name-collision hazard**: `NormalizedGraph` ×2 (NC-3) creates isinstance-mismatch potential — assembly_executor imports the chord-IR type while scena_executor defines a local one. No observed runtime failure in M.2.0 (cross-class isinstance paths between the two were not exercised — **U**).

**Ambiguity register (Assembly):**

| # | Ambiguity | Evidence |
|---|---|---|
| A-A1 | ChorusEffectiveIR computed-then-discarded inside scena resolution | effective_builder.py:3084–3085 — chorus resolution output never returned to caller |
| A-A2 | Extends merge shallow: parent resources/ingress/allow/deny/registry/uses/identity **not inherited** (`copy.copy(fragments[-1])`) | seam S3 / inheritance surface — chorus+assembly identity semantics partially dropped |
| A-A3 | `override` lowering path vs emitter path accept different graph forms | emitter handles assemblies raising.py cannot (raising only personas+scenas) |

---

## 4. Domain: PROVIDER

**Owned truth:** **SPLIT — the most fragmented domain in the system** (row-12 confirmed).

| Semantic facet | Owner today | Evidence |
|---|---|---|
| Authored config (map form) | `ProviderConfigIR` / `ProviderConfigEffectiveIR` value maps | types.py:589–591 / 869–871; scena providers block is **map-only** in grammar (Chord.g4:567–569; string parse-illegal, pinned tests/test_hitl_3_batch_m_provider_contract.py:222–226) |
| Hydrated instance | `RuntimeProviderInstance` | hydration.py:177–188 — canonicalised internal form `provider_config[alias]=backend_name` (hydration.py:887); **config dropped**; map form requires `provider` key; string compat accepted at hydration boundary (row-12 R-C) |
| Registry record | `ProviderRegistryRecordV1` | provider_binding_v1.py:28–59 — call-time, built from workspace metadata (provider_adapter.py:223–255) — **disjoint population from hydration instances** |
| Runtime identity | `ProviderRef` | runtime_classes.py:325–332 |
| Backend registry | `ProviderRegistry` (R2, hub-backed) | providers/registry.py:57–67 |
| Response payload | `ProviderResponse` ×2 | providers/models.py:177–187 (active) vs runtime_classes.py:599–609 (X.8) |
| Cognition dispatch | hardcoded if/elif | cognition/provider/dispatcher.py:16–70 — **zero** `chorais.providers` imports |

**Copied By:** `ProviderRegistryEntry` (provider_backed_tools.py:46–52) — field-identical twin of RecordV1. Hydration provenance from `effective_ir.origins`.

**Ownership verdict: SPLIT** — backend **name** exists in 3 populations (authored value / hub key / binding record); **version** is owner-less; **capabilities** have ≥4 shapes; **selection** has ≥5 independent sites (row-12 register).

**Ambiguity register (Provider):**

| # | Ambiguity | Evidence |
|---|---|---|
| PR-A1 | D6 — TWO scena provider declaration surfaces: providers block vs `metadata["providers"]` (X.5 bootstrap) | context_builder.py:59–63, 193–197; typically `{}` in chord bootstrap; `executable_plan.provider_registry` **never read — dead** |
| PR-A2 | `provider_config` name collision ×3 shapes | hydration.py:887 / binding envelope params / registry params |
| PR-A3 | ProviderRegistry ×3 (R1 deprecated-by-contract, R2 canonical, R3 dead) | execution/registry.py:125 / providers/registry.py:57 / version_negotiation.py:205 (sole importer tests/phase8b9_integration_tests.py:30–33) |
| PR-A4 | Row-12 open asymmetry: scena providers block map-only vs chorus/node blocks string-or-map | Chord.g4:567–569 vs chorus/node grammar |
| PR-A5 | Cognition provider stack bypasses the registry entirely | dispatcher.py:16–70 |
| PR-A6 | Digest-bearing surfaces constrain mutation: `provider_resolution_hash` (envelope.py:105–109, 558–571), X.8.1.N sealing hashes "provider:" keys (execution_envelope.py:1117–1121), chorus canon hash, API freeze x140, hub snapshot x117, guard tests x464/x454 | M.2.1 provider work = re-baseline inventory required |

---

## 5. Domain: RUNTIME (execution structures)

**Owned truth:** two parallel live chains (see round-trip-seams §3):

- **Chain A (runtime CLI):** `ScenaEffectiveIR` → hydration → `RuntimeScena` → `ExecutionEnvelope` (cli/runtime_cli.py:318–322).
- **Chain B (bootstrap):** `ScenaEffectiveIR` → `ScenaAST.from_effective_ir` → validate → expand → canonicalise → `CanonicalScena` → `ExecutablePlanBuilder` → `ExecutablePlan` (chord_to_scena.py:165–308; run_chord.py:513–523).

| Layer | Surface | Location | Role |
|---|---|---|---|
| Semantic normal form | `CanonicalScena` family | scena/canonical.py:121–394 | **OWNER (Chain B)** — "semantic normal form of a scena" |
| Runtime plan | `PredicateIR` / `ExecutablePlan` family | executable_plan.py:24–105 | **OWNER (Chain B runtime)** |
| Hydrated runtime | `RuntimeScena` family | hydration.py:400–498 | **OWNER (Chain A)** |
| Envelope | `ExecutionEnvelope` | runtime/envelope.py:79–90 | Chain A deterministic output (7 determinism hashes cover RuntimeScena surfaces **only**) |
| Loop contract | `RuntimeLoopV2Request`/`Result` | runtime_loop_v2.py:77–98 | **Test-only**; all `Mapping[str, Any]` |
| False claim | `ExecutionPlan` (compiled.py) | scena/compiled.py:248–258 | Docstring: "only structure consumed by runtime" — **zero production callers** |

**Ownership verdict: SPLIT BY DESIGN (two chains), with defects:** the chains are never joined in production, drop **different** fields (entry_stage survives A, lost on B; memory survives neither), and the stage/predicate vocabularies are triple (O7: `TransitionIR.kind` goto/when/on_error · `CanonicalTransition.type` default/conditional/error/always · `PredicateIR.kind` always/conditional/error/never).

**Ambiguity register (Runtime):**

| # | Ambiguity | Evidence |
|---|---|---|
| R-A1 | **on_error degradation defect:** canonicalisation hardcodes `type="default"` (transition_normalisation.py:59, comment "ExpandedTransition carries no type; X.5.3+ may set"); `ExecutablePlanBuilder._normalise_predicate` (executable_plan.py:130–139) then falls through "default" → `PredicateIR(kind="always")`. Net: authored `on_error` transitions **degrade to always** on Chain B | verified 2026-09-28 |
| R-A2 | Stage normalisation keys by NAME — duplicate stage names collapse | canonicalisation StageNormalisationPass |
| R-A3 | Origin history flattened to last entry; parallel edges collapse | canonicalisation passes |
| R-A4 | 5 transition types total (`TransitionIR` / `RuntimeTransition` field-identical / `CanonicalTransition` / `Transition` / `ExecutableTransition`) + 3 predicate vocabularies | overlap O6/O7 |
| R-A5 | `ExecutionPlan` docstring false (zero production callers) | scena/compiled.py:248–258 |
| R-A6 | `ScenaAST._to_python_value` typing leak — raw IR objects embed in AST mappings | scena/ast.py |

---

## 6. Domain: HYDRATION

**Owned truth:** `RuntimeHydrationLayer` owns the authored→runtime realisation for Chain A; its **inputs** are exclusively `ScenaEffectiveIR` (+ PersonaIR/PersonaEffectiveIR for personas).

| Layer | Surface | Location | Role |
|---|---|---|---|
| Input | `ScenaEffectiveIR` | types.py:931–963 | Sole scena hydration input (hydration.py:821+) |
| Transform | `_hydrate_providers` | hydration.py:821–897 | Provider hydration (row-12 semantics) |
| Output | `RuntimeScena` + logs | hydration.py:400–498 | `hydration_logs`, `ordering_index`, `safety_posture="default"` hardcoded :971, `entry_stage` default :1099 |
| Defaults | `EffectiveIRBuilder` | chord/ir/effective_builder.py | **Defaults live HERE** (not `chord/defaults.py` — that file serves the config CLI) |

**Copied By:** `HydrationLogEntry` (hydration.py:154–165) — carries `provenance`; `origins` dict read from `effective_ir.origins`.

**Ownership verdict: OWNED** (RuntimeHydrationLayer), with the **widest seam in the system** (S5): hydration drops memory/ingress/allow/deny/registry/run/artifact_graph/metadata/governance_envelope/stage_order/concurrency_determinism/replay_metadata/uses-beyond-first/_conflicts/injected/provenance/dsl_name/seq/logical_tick + stage governance/parallel/timeout/with-block fields. All drops are invisible to replay because the 7 determinism hashes cover RuntimeScena surfaces only (S6 lossless+additive).

**Ambiguity register (Hydration):**

| # | Ambiguity | Evidence |
|---|---|---|
| H-A1 | `chord_to_scena` (Chain B) **bypasses hydration entirely** — no RuntimeScena, no hydration_logs | chord_to_scena.py:165–308 |
| H-A2 | Provider hydration drops config (`provider_config[alias]=backend_name` only) | hydration.py:887 |
| H-A3 | Hydration instances vs binding-v1 records = disjoint populations | provider_adapter.py:223–255 |

---

## 7. Domain: EFFECTIVE

**Owned truth:** authored IR + file declarations + stdlib registry (`ScenaRegistry`).

**Key finding (M.2.0-F):** Effective is **DERIVED and load-bearing — not canonical, not a cache, not transitional-only**. Evidence:

- Effective is never raised to text: `raising.py` imports authored types only (raising.py:39–57) — there is no Effective→Chord path.
- `ScenaEffectiveIR` is the **sole hydration input** (Chain A) and the **bridge input** for Chain B (`ScenaAST.from_effective_ir`, ast.py:208–218).
- `EffectiveIRBuilder` is the single production resolution authority (defaults + governance + provenance tagging).
- 11 Effective mirrors (types.py:865–920) are **pure adapter re-typings**; 5 semantic domains / 6 classes runtime-orphaned (memory, ingress ×2, allow, deny, run).
- `ChorusEffectiveIR` is an **Accidental** element: computed and discarded (effective_builder.py:3084–3085).
- Second producer (`inheritance.py:154–254`) is test-only with a degraded shape (no profile_refs).

**Classification verdict (proposed, not declared):** `Canonical = authored IR (types.py)`, `Effective = derived-resolution layer`, `mirrors = adapters`, `ChorusEffectiveIR = accidental`, `inheritance.py producer = test-only duplicate`.

**Ambiguity register (Effective):**

| # | Ambiguity | Evidence |
|---|---|---|
| E-A1 | Naming: suffix family (`PersonaEffectiveIR`) vs prefix (`EffectiveAssemblyIR`) vs `SafetyEffectiveIR` (drops "Config") vs V2 family (`EffectiveScenaIRv2`) | types.py |
| E-A2 | Effective family has **two producers** (effective_builder + expansion engine) | expansion engine consumers test-only |
| E-A3 | S4 asymmetry: persona drops merge trace + profile_refs; chorus drops concurrency_determinism; scena drops seq/logical_tick (except parallel_actions) | seam S4 |

---

## 8. Domain: PROVENANCE

**Owned truth:** **SPLIT — two clean domains + one orphaned delegation.**

| Sub-domain | Owner today | Evidence |
|---|---|---|
| Compile-time value tags | `ValueIR.provenance: str` (+ constants types.py:69–71) | Nothing reads it at runtime (`value_to_python` drops tags, hydration.py:779–782); INJECTED never written in production |
| Compile-time origins | `origins: dict[str, str]` on AssemblyIR:435 / EffectiveAssemblyIR:550 / ScenaIR:973 / ScenaEffectiveIR:936 | Second compile-time representation; feeds hydration (`effective_ir.origins`); **never reconciled with ValueIR tags** |
| Runtime chains | `ProvenanceBundle` machinery (provenance_chain.py:43–591) + certification family | **NAME COLLISION**: `ProvenanceBundle` ×2 (replay_contract.py:290–299 vs routing/route_provenance.py:65–76) |
| Execution provenance | `ExecutionProvenance` / `EnvelopeSealingMetadata` (execution_envelope.py:106–151) | X.8.1.N sealing hashes |
| Transport | natos fragment kind `"provenance"` (natos_envelope.py:120) | Untyped data |
| Hydration provenance | `HydrationLogEntry.provenance` (hydration.py:154–165) | Legitimate seam |

**Ownership verdict: SPLIT** (value-tags vs origins vs runtime chains are **distinct concepts** — the M.0 verdict stands).
**Gaps/orphans:**

- "ECOS-scoped" provenance = unfulfilled delegation — no runtime consumer of `ValueIR.provenance`.
- `last_provenance_bundle` built then dropped (dead-end).
- `ProvenanceEnricher` test-only.
- natos `"deterministic": True` hardcoded :196 — assertion, not measurement.
- **Nondeterminism inside provenance surfaces:** attacher wall-clock (:103/:172), crc/ece/replay uuid4s.

**Verdict carried forward:** a unified `ProvenanceIR` would be the **8th runtime provenance representation** → violates C-Q1/M-R3. Do not create. Legitimate seam = `origins` + `HydrationLogEntry.provenance`.

---

## 9. Domain: COGNITION

**Owned truth:** cognition owns **NO IR** (all carriers are projections/adapters/dict envelopes; only runtime-state structure = `DeterministicTraceEngine` hash chain).

| Layer | Surface | Location | Role |
|---|---|---|---|
| Authored | `PersonaIR.cognition` / `ClusterIR.cognition` (`dict[str, ValueIR]`) | types.py:455 / 473 | **OWNER** of authored cognition semantics |
| Resolved | merged into `PersonaEffectiveIR.fields` / `ClusterEffectiveIR.fields` | effective_builder.py:2188–2192 / 2268–2272 | Resolution authority |
| Boundary | `chord_adapter._map_fields` → private `_value_ir_to_primitive` | cognition/registry/chord_adapter.py:24–25 → pipeline_v2/lowering.py:39–54 (import at chord_adapter.py:17) | **Single typing choke point** — ValueIR → primitives; `Mapping[str, Any]` loss |
| Engine contract | `PersonaModel` / `ClusterModel` | cognition/engine/contracts.py:19–30 / 37–48 | Engine-side contract; `weights` hardcoded `{"base": 1.0}` — **no chord IR counterpart (ownership gap)** |
| Runtime state | `DeterministicTraceEngine` hash chain | cognition/engine/ | Only runtime-state structure |

**Ownership verdict: OWNED on the chord side** (PersonaIR.cognition → Effective fields → PersonaModel), **AMBIGUOUS on the engine side** (weights synthetic; 35 `NotImplementedError` stubs in engine/__init__.py vs docs saying 34; `cognition_commands.py` CLI route dead; `runtime_orchestration/` 45 files orphaned; engine does not attach to the chorais runtime today).

**Ambiguity register (Cognition):**

| # | Ambiguity | Evidence |
|---|---|---|
| C-A1 | `weights` has no authored IR counterpart — engine-side synthetic | contracts.py |
| C-A2 | Typing lost at one choke point via a **private** cross-package import | chord_adapter.py:17 |
| C-A3 | Engine stub-count drift: 35 vs documented 34 | engine/__init__.py |
| C-A4 | CLI route `cognition run|explain|inspect` dead (M.0 finding stands) | cli/cognition_commands.py |

---

## 10. Cross-Domain Ambiguity Register (consolidated)

| # | Ambiguity | Domains | Severity for M.2.1 |
|---|---|---|---|
| X-1 | Provider backend-name split across 3 populations; version owner-less; capabilities ≥4 shapes; selection ≥5 sites | Provider | **High** (P5) |
| X-2 | Two live chains from ScenaEffectiveIR, never joined, dropping different fields | Runtime/Hydration/Effective | **High** (P3/P8) |
| X-3 | on_error→always transition degradation (canonicalisation + predicate fall-through) | Runtime | **High** (P3) |
| X-4 | Same-name distinct-semantics pairs: PersonaIR, AssemblyIR, GovernanceContext, ExecutionContext | Language/Cognition/Scena | **High** (P1, defer-list) |
| X-5 | Field-identical twins: ProviderRegistryEntry≈RecordV1, TransitionIR≡RuntimeTransition, Effective-mirror family | Provider/Runtime/Effective | Medium (P5, P4) |
| X-6 | Accidental/orphaned surfaces: ChorusEffectiveIR discarded; AsBlockIR dead; R3 registry dead; executable_plan.provider_registry never read; last_provenance_bundle dead-end | multiple | Medium (P2, P4, P5) |
| X-7 | Provenance re-authoring (`merge_cognition_and_config`) + nothing reads ValueIR.provenance at runtime | Provenance | Medium (P7) |
| X-8 | Triple stage/predicate vocabularies (O6/O7) | Runtime | Medium (P3) |
| X-9 | `__all__` drift: 4 classes missing (WithBlockIR, AsBlockIR, DependencyEdgeIR, ConcurrencyDeterminismIR) | Language IR | Low (P6) |
| X-10 | Determinism assertions hardcoded (`"deterministic": True` natos :196) + wall-clock/uuid4 inside provenance surfaces | Provenance/Runtime | Medium (defer candidate) |

---

## 11. M-S8 Evidence Sufficiency Statement

For every proposed M.2.1 action in `state-of-the-union.md` §M.2.1, the five M-S8 proofs (semantic owner, active consumers, lifecycle position, round-trip impact, runtime impact) are supplied or explicitly flagged U. Actions without complete evidence are deferred, not proposed.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — M.2.0 M-S7 review