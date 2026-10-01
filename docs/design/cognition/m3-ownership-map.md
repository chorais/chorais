# Batch M / M.3.0 — Cognition Ownership Map

- **Phase:** M.3.0-B — Ownership Walk (read-only analysis; no mutations)
- **Tranche:** HITL-3 / Batch M · **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Status:** COMPLETE — input to M-S7 pause review
- **Standing rules:** M-S8 · M-S9 · M-S10 · C-Q1 · C-Q6
- **Companion documents:** `m3-state-of-the-union.md` · `m3-runtime-attachment-map.md` · `m3-provider-authority-analysis.md` · `m3-capability-gap-register.md` · `m3-mutation-proposals.md`
- **Method:** targeted reads plus exhaustive grep sweeps (`\.cognition\b` across `chorais/chorais/**`; `cognition` across `chorais/chorais/runtime/**`; `value_ir_to_primitive` across all of `chorais/**`; `PersonaModel(` construction sites; `PersonaExecutor|persona_ir=` call-site sweep). M.2.1 pipeline_v2 twins (`PersonaResolutionRecord`, `AssemblyLoweringBundle`) treated as non-carriers throughout.

---

## 1. Chain Diagram — Authored → Parsed → Resolved → Effective → Model → Registry → Runtime → Execution

```
AUTHORED .chord source
  persona > X@Y { cognition {…} config {…} }   |   legacy: persona > cognition X@Y {…}
        │
        │  H1 Authored→Parsed …………………………………………………… LOSSY (seams S1/S2)
        │    chord/parser/ast.py:912 visitPersonaCognitionDecl (legacy split form)
        │    chord/ir/builder.py:1746-1756 build_persona_ir (unified): cognition ← body["cognition"] ONLY
        │    chord/ir/builder.py:1791-1831 legacy split forms (BATCHK-DEP-001 diagnostic :1791-1797)
        │    chord/ir/builder.py:372-401  cross-file collation: later-decl-WINS whole-dict
        │                                cognition replacement (:383-388) — earlier authored block
        │                                dropped SILENTLY (no key merge, no diagnostic)
        ▼
PARSED/RESOLVED   PersonaIR.cognition: dict[str, ValueIR]   (chord/ir/types.py:476)
        │
        │  H2 Parsed→Resolved (uses-merge lowering) …………… LOSSLESS + ADDITIVE
        │    chord/ir/builder.py:1878-1980 _resolve_persona_uses[_for] (invoked builder.py:478)
        │    transitive, declaration-ordered, caller-wins (Addendum 7 §5/§3)
        │    conflicts → overrides["_conflicts"] (:1943-1949, :1973-1974)
        │    merged values tag_derived + deep-copied (:1954) — authored values never dropped
        ▼
RESOLVED   PersonaIR{cognition, config, overrides["_conflicts"]}
        │
        │  H3 Resolved→Effective …………………………………………… LOSSY-ASYMMETRIC (seam S4) — representation SPLIT
        │    chord/ir/effective_builder.py:2202 build_effective_persona
        │      pure surface   persona_cognition = strip_injected_values(deepcopy(cognition)) :2270
        │                     (uses-merged INJECTED values stripped by policy — K.5)
        │      merged surface fields = merge_cognition_and_config(...) :2204 (def :1315-1337)
        │                     config WINS key collisions; recursive MapIR merge
        ▼
EFFECTIVE   PersonaEffectiveIR{persona_cognition :536 | fields}   (chord/ir/types.py:534)
        │
        │  H4 Effective→Model ………………………………………………… SPLIT — two adapters, two semantics
        │    A (merged): cognition/registry/chord_adapter.py:148-167 compile_chord_file
        │             → _persona_model_payload :44 cognition ← effective.fields
        │               (config flattened INTO cognition; config hardcoded :45-48) ……… LOSSY
        │    B (pure):   chord_adapter.py:191-192 materialize_persona_ir
        │             → _persona_model_payload_from_ir :115-128 cognition ← persona_ir.cognition
        │               via _map_fields :29-37 → value_ir_to_primitive (types.py:123) … LOSSLESS for primitives
        ▼
MODEL   PersonaModel.cognition: Mapping[str, Any]   (cognition/engine/contracts.py:20 — CANONICAL)
        [stub twin: cognition/engine/__init__.py:23 · test mock: tests/unit/test_ciet_2_9_6_cognition_engine_x2906.py:20]
        │
        │  H5 Model→Registry ………………………………………………… SPLIT — cognition-side YES, chorais hub NO
        │    cognition/registry/resolve.py:114-156 (stdlib resolution); :159-181
        │    _resolve_from_runtime_hub (_coerce_runtime_model :277-286 → materialize_persona_ir
        │    — the ONLY potential hub→cognition handoff)
        │    chorais/execution/hub.py:190 RuntimeRegistryHub: get_persona :1815-1825 returns plain
        │    dict payloads (chorais/persona/registry.py:76-93); prod registrations are
        │    {name, version} only (chorais/cli/runtime_cli.py:158-159) →
        │    NO cognition dict ever materialises in the runtime hub
        ▼
REGISTRY
        │
        │  H6 Registry/Runtime→Hydration …………………………… LOSSY + ORPHANED-IN-PROD (seam S5)
        │    chorais/runtime/hydration.py:724-749 hydrate_persona_effective
        │      → _build_runtime_persona(cognition=persona_cognition, …) :734-737
        │        [SOLE consumer of PersonaEffectiveIR.persona_cognition]
        │    hydrate() :645-695 takes OPTIONAL persona_effective_ir; _hydrate_persona :900-958
        │    prod caller chorais/cli/runtime_cli.py:318-320 OMITS it → runtime_persona always None
        ▼
RUNTIME   RuntimeScena.persona (hydration.py:429); RuntimePersona.cognition :219
          (its `configuration` property :264-280 EXCLUDES cognition)
        │
        │  H7 Hydration→Envelope ………………………………………… LOSSLESS + ADDITIVE, HASH-ONLY (seam S6)
        │    chorais/runtime/envelope.py:108 persona_resolution_hash ← :575-586
        │    canonical_hash(runtime_scena.persona.to_canonical_dict()) — no field-level read
        ▼
ENVELOPE   ExecutionEnvelope (chorais/runtime/envelope.py:80)
        │
        │  H8 Envelope→Execution ……………………………………… ORPHANED — authored cognition never present
        │    scena_executor.py:735-756  synthesizes PersonaIR/ClusterIR(cognition={}, config={})
        │    cluster_executor.py:150-156 routes with cognition={}
        │    sutarti/engine/runtime/engine.py:1543-1555 delegation with cognition={}
        │    execution_engine.py:357 execute_end_to_end_pipeline — TEST-ONLY
        │    only live field read: persona_executor.py:724-731 _persona_fields
        │      → "provider" :646-647 / "model" :676-677 routing STRINGS (not cognition semantics)
        ▼
EXECUTION   — no terminal consumer of authored cognition values anywhere in the chorais runtime

PARALLEL TERMINAL (outside the chorais runtime — the ONLY real terminal consumer of authored cognition):
  cognition/cli/main.py:110-141 → resolve → CognitionEngineRuntime.execute
  (cognition/engine/runtime.py:36) → PersonaPromptBuilder embeds PersonaModel.cognition into
  prompt["persona"] (cognition/prompt_builder/persona.py:75-80) → LLM
  debug surfaces: cognition/ui/persona_viewer.py:144-148 ; cognition/tools/debug_personas.py:132-137
```

**Hop-verdict summary:** Authored→Parsed LOSSY (S1/S2, collation) · Parsed→Resolved LOSSLESS+additive · Resolved→Effective LOSSY-ASYMMETRIC (S4) · Effective→Model SPLIT (A LOSSY / B LOSSLESS-for-primitives) · Model→Registry SPLIT (engine-side live / hub no-op) · Registry→Hydration LOSSY+orphaned (S5) · Hydration→Envelope LOSSLESS+additive hash-only (S6) · Envelope→Execution ORPHANED.

---

## 2. Carrier Table

| Carrier | Owner | Producers | Consumers | Adapter | Terminal runtime consumer | Verdict |
|---|---|---|---|---|---|---|
| `PersonaIR.cognition` (chord/ir/types.py:476) | Chord authored IR — **single source of truth** | `build_persona_ir` builder.py:1746-1756 (unified), :1810-1831 (legacy); collation :372-401; uses-merge :1878-1980 (additive, `tag_derived`) | effective_builder.py:2270, :2204; chord_adapter.py:115-128; emitter common.py:147-153 | `value_ir_to_primitive` (types.py:123) at the cognition boundary | **None — orphaned** (executors synthesize `cognition={}`) | Authoritative truth; never read at chorais runtime execution |
| `ClusterIR.cognition` (types.py:502) | Chord authored IR | `build_cluster_ir` builder.py:1982 (def anchor); collation :408-434 | effective_builder (ClusterEffectiveIR); orchestration_surface_compatibility.py:215-217 | `value_ir_to_primitive` | None — orphaned | Same lifecycle as persona cognition |
| `PersonaEffectiveIR.persona_cognition` (types.py:536) | Effective surface (derived, pure) | `build_effective_persona` effective_builder.py:2270 (callers :2022, :2362; minor_to_major.py:135; chord_adapter.py:166) | hydration.py:734-737 — **sole consumer** | `strip_injected_values` + deepcopy | None in prod (hydration unwired: runtime_cli.py:318-320) | Orphaned-by-unwiring; semantic twin of `fields` |
| `PersonaEffectiveIR.fields` (types.py:534) | Effective surface (derived, merged) | `merge_cognition_and_config` :1315-1337 via :2204 | chord_adapter.py:44; persona_executor.py:725-726 | none (already `dict[str, ValueIR]`) | `PersonaModel.cognition` (path A) → cognition CLI LLM; PersonaExecutor provider/model strings | **Semantic duplication** of `persona_cognition` with config-wins collision semantics |
| `PersonaModel.cognition: Mapping[str, Any]` (cognition/engine/contracts.py:20) | Cognition engine contract — **canonical** | `PersonaDefinition.load_from_dict` (cognition/persona/model.py:55) ← chord_adapter payloads A/B | prompt_builder/persona.py:75-80; cluster.py:42-47; ui/persona_viewer.py:144-148; tools/debug_personas.py:132-137; cli/main.py:110-141 | `_map_fields` chord_adapter.py:29-37 → `value_ir_to_primitive` | **REAL**: cognition CLI resolve → `CognitionEngineRuntime.execute` → prompt → LLM | Canonical carrier; fed only via cognition/registry adapters |
| `PersonaModel` stub (cognition/engine/__init__.py:23) | Stub universe | None — `ContractLoader.load_persona` :257 raises NotImplementedError | None outside stubs/tests | — | None | **Structural duplication / dead name-twin** |
| Test-mock `PersonaModel` (tests/unit/test_ciet_2_9_6_cognition_engine_x2906.py:20) | Test-local | test | test | — | None | Mere name similarity |
| `RuntimePersona.cognition` (chorais/runtime/hydration.py:219) | Chorais hydration layer | `_build_runtime_persona` :734-737 | `to_canonical_dict` → envelope hash :575-586; `configuration` property :264-280 **excludes** it | `value_to_python` :95-105 family | Hash-only, and tests only | Orphaned in prod; not a semantic read |
| Hub persona payloads (chorais/execution/hub.py:1815-1825; chorais/persona/registry.py:76-93) | Chorais `RuntimeRegistryHub` | runtime_cli.py:158-159; scripts/regenerate_core_hashes.py:223 | Executors via `get_persona` | none | None — payloads are `{name, version}` only | Name overlap with `PersonaIR` only — no cognition semantics |
| `overrides["_conflicts"]` (builder.py:1943-1949, :1973-1974) | Chord IR derived surface | `_resolve_persona_uses_for` | **Not found downstream** (UNKNOWN beyond IR) | derived MapIR tags | None found | Derived conflict ledger — consumer audit open |
| `value_ir_to_primitive` codec (types.py:123-150) | Chord IR — **ratified boundary (Batch M R-G)** | — (it *is* the adapter) | chord/pipeline_v2/lowering.py:7-17 (metadata/resources/ingress/governance/invocation — non-cognition); cognition/registry/chord_adapter.py:15-21 | itself | n/a (infrastructure) | Ratified; ≥6 private re-implementations duplicate it (§3 item 5) |
| pipeline_v2 twins `PersonaResolutionRecord` / `AssemblyLoweringBundle` (chord/pipeline_v2/assembly_lowering.py:32-42 / :85-96) | pipeline_v2 normalized metadata | assembly lowering | pipeline_v2 | none | None — metadata only, no cognition dicts | Name-similar to `PersonaIR`/`AssemblyIR`; NOT cognition carriers |

**Name-similarity non-carriers** (flagged so future audits don't chase them): `cognition/execution_integration.py` `CognitionSemanticPipeline` (NATOS file analysis, never touches `PersonaModel`); `_EXPANSION_CATEGORIES` containing `"cognition"` (builder.py:79-89) and the chorus-expansion category list (orchestration_surface_compatibility.py:3566-3576) — category labels, not the semantic domain; `scena_persona_builder.py:196-202` reads only a `has_cognition` boolean.

---

## 3. Ownership Ambiguities (proven)

1. **Same field name, two semantics at H4** — `_persona_model_payload` feeds merged `effective.fields` into `PersonaModel.cognition` while `_persona_model_payload_from_ir` feeds pure `persona_ir.cognition`. Which is the ratified engine boundary is undecidable from code; the merged variant silently rewrites what "cognition" means. **[Load-bearing ambiguity — MP-1]**
2. **Dual EffectiveIR representation** — `persona_cognition` (pure) and `fields` (merged) exist simultaneously with no consistency mechanism; consumers pick arbitrarily (hydration → pure; chord_adapter path A and PersonaExecutor → merged). **[Load-bearing ambiguity — MP-1]**
3. **Later-decl-wins collation** (builder.py:383-388) replaces authored `cognition` whole-dict across files/declarations — silent data loss, no diagnostic (contrast: uses-conflicts ARE recorded). **[M-S9 tension — MP-10]**
4. **Emitter mislabel** — `_emit_effective_persona` (chord/emitter/common.py:166-168) emits merged `fields` under a `cognition` header; round-trip re-authoring would flip config keys into the cognition block.
5. **Codec proliferation** — ratified `value_ir_to_primitive` (types.py:123) vs private re-implementations: `effective_builder.py` ×2 (:1878-1894, :1942-1961), `hydration.py` `value_to_python` (:95-105), `persona_executor.py` `value_ir_to_python` (:800, exported :823-833), plus equivalents in `context.py`, `memory/runtime.py`, `orchestration_surface_compatibility.py`. One boundary contract, many divergent implementations.
6. **Stub vs canonical PersonaModel** — `cognition/engine/__init__.py:23` shadows `contracts.py:20` with a narrower frozen dataclass; which one a consumer gets depends on import path.
7. **RuntimePersona orphaned in prod** — hydration supports full persona cognition (`RuntimePersona.cognition`, hydration.py:219) but the only production caller omits `persona_effective_ir` (runtime_cli.py:318-320); consequently `persona_resolution_hash` covers payload metadata only in prod (exact `RuntimePersonaContext.to_canonical_dict()` field set: not independently re-verified).
8. **Executor cognition stubs** — scena/cluster/sutarti executors execute with `cognition={}`; `PersonaExecutor`'s only field reads (provider/model, persona_executor.py:646-647, :676-677) must therefore be satisfied from context overrides/expansions, never authored cognition. PersonaExecutor's `persona_ir` is purely caller-supplied (:106-113) — the hub is attached to context, not consulted for IR (:188-192).
9. **AssemblyExecutor persona-IR provenance** — it delegates to Persona/Cluster executors (assembly_executor.py:68-84) but its `persona_ir` source was not directly verified (UNKNOWN; likely the same synthesized stubs).
10. **`overrides["_conflicts"]` has no verified downstream consumer** — is the conflict ledger ever read (emitter, effective builder, tooling), or is it write-only?
11. **Hub "personas"/"clusters" registries vs PersonaIR/ClusterIR** — no type linkage; a reader could assume `get_persona` returns cognition-bearing IR. It returns a flat payload dict.
12. **types.py:127 docstring claim — resolved ACCURATE** (previously flagged UNKNOWN): `chord/pipeline_v2/lowering.py:7-17` does import and use `value_ir_to_primitive` — but for metadata/resources/ingress/governance/invocation surfaces only, i.e. pipeline_v2 is a codec consumer, not a cognition carrier.
13. **`build_cluster_ir` internals** — def anchored at builder.py:1982 and collation verified at :408-434, but its cognition-block handling was not line-verified in detail (low confidence; presumably mirrors `build_persona_ir`).

---

## 4. Explicit Answers (M.3.0-B requirements)

**Does PersonaModel ever receive real chord-authored cognition?**
**Yes — but only through the two `cognition/registry/` adapters, and never through the chorais runtime pipeline.** There are exactly two non-test construction sites of `PersonaModel` (both inside `PersonaDefinition.load_from_dict`, cognition/persona/model.py:55; the only other is the test mock):

1. **Merged/lossy path** — `compile_chord_file` (chord_adapter.py:148-167): `.chord` → IRBuilder → EffectiveIRBuilder → `_persona_model_payload` puts `effective.fields` (the cognition+config **merge**, config-wins) into `PersonaModel.cognition` (:44) and hardcodes `config` (:45-48). Real authored cognition *values* reach the model, but the pure cognition surface is destroyed and config keys are mislabeled as cognition.
2. **Pure path** — `materialize_persona_ir` (chord_adapter.py:191-192 → `_persona_model_payload_from_ir` :115-128): puts `persona_ir.cognition` (the authored+uses-resolved surface) directly into `PersonaModel.cognition`, via the ratified codec — **lossless for primitive-representable ValueIR**. Reached from stdlib resolution (resolve.py:114-156) and the runtime-hub coercion path (resolve.py:159-181 → `_coerce_runtime_model` :277-286).

**Not** via the chorais runtime: no `PersonaModel(` construction exists anywhere under `chorais/chorais/`; the runtime hub's persona payloads carry no cognition (runtime_cli.py:158-159 registers `{name, version}`), so the resolve.py:159-181 hub path has nothing cognition-bearing to coerce in production (what `_coerce_runtime_model` does with metadata-only payloads: UNKNOWN).

**Per-field owner/consumer/adapter/derived/terminal classification:** see §2 carrier table.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — M-S7 review requested on `m3-mutation-proposals.md`