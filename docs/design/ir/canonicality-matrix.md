# Batch M / M.2.0 — Canonicality Matrix (Deliverable J)

- **Phase:** M.2.0 — IR State-of-the-Union, Canonicality & Semantic Ownership Analysis
- **Tranche:** HITL-3 / Batch M
- **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Mutation policy:** READ-ONLY ANALYSIS (as written). **M.2.0 CLOSED — ratified 2026-09-28 (§0 Ratification Overlay); M.2.1 mutations EXECUTED per §0.1 ledger (2026-09-28).**
- **Standing rules:** M-S8 (no rename/merge/retire without ownership proof: semantic owner, active consumers, lifecycle position, round-trip impact, runtime impact) · C-Q1 (map-and-extend existing IR; new IR only on proven gap) · M-R3 (no duplication) · C-Q6 (round-trip contract: Zed proposes, tech lead approves).
- **Companion documents:** `state-of-the-union.md` (unified output + M.2.1 proposal) · `semantic-ownership-map.md` · `round-trip-seams.md`.
- **Foundation:** M.0 IR surface map (`conversation_history/HITL-3/Batch-M/m0-drafts/C-ir-surface-map.md`); all `file:line` citations re-verified 2026-09-28.

---

## 0. Ratification Overlay (2026-09-28 — Tech Lead)

M.2.0 accepted in full; the rows in this document are **evidence-based classifications** and remain the record. Where the ratification changed the *governance status* of a surface, the change is recorded here (full record: session log §14.4).

| Surface (row ref) | Analysis status | Ratified governance status (2026-09-28) |
|---|---|---|
| `chord/ir/types.py` family (§2, all rows) | Canonical inventory | **AF-1: primary source of IR truth** — authoritative for M.2+ |
| Effective family (§2.6, §2.11) | Derived-load-bearing | **AF-2: Derived, Load-bearing, Non-canonical** — derived-resolution layer; never promoted to canonical |
| pipeline_v2 family (§3) | Shadow / Test-only / Shadow projections | **AF-7: Shadow, Broken, Non-authoritative**; ADR-0078 remains proposed; future disposition open |
| `AsBlockIR` (§2.4) | Dead | **Retirement authorised (R-F)** |
| `PipeCallIR` alias (§2.1) | Legacy | **Retirement authorised (R-F)** — sole consumer `node_executor.py:23,331` migrates to `FilterCallIR` |
| `__all__` drift — WithBlockIR, DependencyEdgeIR, ConcurrencyDeterminismIR (§1) | Register note | **Repair authorised (R-F)** |
| `ChorusEffectiveIR` (§2.6) | Accidental | **Stop-computing authorised (R-D)** unless a real consumer is discovered |
| Effective mirrors (§2.11) | Active·AD adapters | **Mirror-family consolidation authorised (R-D)** — structural only, no semantic field changes |
| `EffectiveAssemblyIR` (§2.6) | Prefix-naming inconsistency | **Rename to `AssemblyEffectiveIR` authorised (R-D)** |
| `PersonaIR` / `AssemblyIR` pipeline_v2 twins (§3) | Shadow / Test-only | **Rename authorised (R-B): `PersonaResolutionRecord` / `AssemblyLoweringBundle`** |
| `ProviderRegistryEntry` ≈ `ProviderRegistryRecordV1` (NC-11, §8) | Field-identical twin | **Merge authorised (R-E)** |
| `ProviderRegistry` R3 (§8) | Dead | **Retirement authorised (R-E)**; R1 deprecation to be recorded (R-E) |
| `executable_plan.provider_registry` field (§5) | Never read — dead | **DELETE authorised (R-E)** — ownership evidence supports deletion over wiring |
| `RuntimeTransition` (§5) | Legacy re-declaration | Unchanged — not in M.2.1 scope (no ruling issued) |
| Name collisions NC-3…NC-13 (§9) | Catalogued | Renames **deferred** (defer list, §12 of state-of-the-union); no ruling issued |

**New standing rule M-S9 (No Silent Semantic Degradation)** is now in force and applies to all future classification changes: transitions must preserve, canonicalise, or fail — silent weakening of authored semantics is prohibited (reference case: on_error → always, AF-4).

### 0.1 M.2.1 Execution Ledger (2026-09-28 — mutations executed)

All sanctioned M.2.1 mutations are COMPLETE. Authorisation: P1, P3, P4, P5
(scoped subset), P6, P7, R-A option (c) — plus the Q-M2.1-1 / Q-M2.1-2
amendments (R-D.1). Full records in the session log:

| Authorised item | Ruling | Execution | Session log |
|---|---|---|---|
| P6 IR hygiene (AsBlockIR, PipeCallIR alias, `__all__` drift) | R-F | ✅ COMPLETE | §14.5.1 |
| P1 twin renames (pipeline_v2 `PersonaResolutionRecord`, `AssemblyLoweringBundle`) | R-B | ✅ COMPLETE | §14.5.2 |
| P3 on_error repair (D-1) + contract pins | R-C | ✅ COMPLETE | §14.5.3 |
| R-A option (c) — unmask silent V2 exception paths | R-A(c) | ✅ COMPLETE | §14.5.5 |
| Pre-R-D evidence snapshot checkpoint | M-S7 pause | ✅ CLOSED | §14.6 |
| R-D item 1 — chorus validation-preserving extraction (Q-M2.1-1 Option C; Q-M2.1-2 Option A) | R-D.1 | ✅ COMPLETE | §14.7–14.8 |
| R-D item (b) — test-only inheritance producer retired | R-D | ✅ COMPLETE | §14.9 |
| R-D item (a) — mirror-family consolidation (11 aliases) | R-D | ✅ COMPLETE | §14.10 |
| R-D item (c) — `EffectiveAssemblyIR` → `AssemblyEffectiveIR` rename | R-D | ✅ COMPLETE | §14.11 |
| R-E.1 `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1` merge | R-E | ✅ COMPLETE | §14.12 |
| R-E.2 R3 `ProviderRegistry` retirement | R-E | ✅ COMPLETE | §14.12 |
| R-E.3 R1 deprecation record | R-E | ✅ COMPLETE | §14.12 |
| R-E.4 dead `provider_registry` field deletion | R-E | ✅ COMPLETE | §14.12 |
| R-G ×4 (Literal provenance; boundary contract; codec re-home; derived tagging) | R-G | ✅ COMPLETE | §14.13 |
| R-H round-trip contract draft package | R-H | ✅ DRAFT COMPLETE — C-Q6 return, no enforcement | §14.14 → `round-trip-contract-draft.md` |
| P2 full V2 repair/retirement; ADR-0078; backend/capability/selection unification | — | ⛔ NOT authorised (R-A, R-E constraints) — future disposition | — |
| NC-3…NC-13 renames; `RuntimeTransition` re-declaration | — | ⛔ Deferred — no ruling issued | — |

---

## 1. Method & Census Basis

- Census executed against the authoritative tree (`chord/ir/types.py`, `chord/pipeline_v2/`, `chorais/`, `cognition/`), excluding `__pycache__`, `graphify-out/`, `archive/`, `reference/`.
- `chord/ir/types.py` defines **78 classes**; `__all__` (types.py:1025–1101) lists **75 entries = 74 classes + 1 alias** (`PipeCallIR = FilterCallIR`, types.py:129).
- **`__all__` drift (verified 2026-09-28):** 4 defined classes are missing from `__all__`:
  `WithBlockIR` (types.py:689), `AsBlockIR` (types.py:697), `DependencyEdgeIR` (types.py:716), `ConcurrencyDeterminismIR` (types.py:730).
  *(Note: the M.0 record listed 3 of these; the 2026-09-28 census confirms DependencyEdgeIR is also absent. This is a register correction, recorded here and in the session log §14.2.)*
- Every classification below is evidence-anchored. Where consumption could not be fully verified within M.2.0, the row is marked **U** and the item appears in the Unknown Register (§10).

### Legend

| Column | Meaning |
|---|---|
| Canonical | Authoritative truth for its lifecycle stage |
| Derived | Computed from another surface |
| Transitional | Intermediate form expected to be consumed onward |
| Runtime | Consumed by a live execution path (Chain A hydration or Chain B bootstrap — see `round-trip-seams.md` §3) |
| Status | See status legend below |

**Status legend:**

| Status | Meaning |
|---|---|
| Active | Produced and consumed in production code paths |
| Active·RT | Active **with** runtime consumers (hydration / execution paths) |
| Active·AD | Active but adapter/re-typing only — adds no semantics beyond the source surface |
| Legacy | Still referenced but superseded naming/semantics; retirement candidate |
| Shadow | Parallel semantics to an authoritative surface under the same or confusable name |
| Transitional | Intermediate, partial adoption |
| Test-only | Produced/consumed only by tests |
| Dead | No references outside its own definition (or dead code path); retirement candidate |
| Accidental | Computed but result discarded; no production consumer |

---

## 2. `chord/ir/types.py` — Authoritative Compile-Time IR (78 classes + 1 alias)

### 2.1 Value scalars & interpolation (14 classes + 1 alias)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ValueIR` | types.py:74–78 | YES | — | — | YES | Active·RT | Base of all values; `provenance: str` (kw_only, compare=False). Nothing reads the tag at runtime (hydration.py:779–782) — see ownership map §9 |
| `ScalarIR` | types.py:81–82 | YES | — | — | YES | Active·RT | Marker base |
| `StringIR` | types.py:85–87 | YES | — | — | YES | Active·RT | — |
| `NumberIR` | types.py:90–92 | YES | — | — | YES | Active·RT | — |
| `BooleanIR` | types.py:95–97 | YES | — | — | YES | Active·RT | — |
| `NullIR` | types.py:100–102 | YES | — | — | YES | Active·RT | — |
| `ListIR` | types.py:105–107 | YES | — | — | YES | Active·RT | Empty = explicit-remove in inheritance (inheritance.py:80–81) |
| `MapIR` | types.py:110–112 | YES | — | — | YES | Active·RT | Also carries `_conflicts` records (K.2) |
| `ReferenceIR` | types.py:115–117 | YES | — | — | YES | Active·RT | Dotted reference |
| `FilterCallIR` | types.py:120–125 | YES | — | — | YES | Active·RT | Canonical name for filter/pipe calls |
| `PipeCallIR` | types.py:129 | — | — | — | — | **Legacy** | Alias `= FilterCallIR`. Sole prod consumer: `node_executor.py:23,331` |
| `InterpolationIR` | types.py:132–162 | YES | — | — | YES | Active·RT | Legacy `pipes=` ctor alias (L157–162); filters preserved AST→IR (seam S2) |
| `InterpolatedStringIR` | types.py:165–167 | YES | — | — | YES | Active·RT | — |
| `HeredocIR` | types.py:170–176 | YES | — | — | YES | Active·RT | — |

### 2.2 Named refs & dependency family (5 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `NameVersionRef` | types.py:215–228 | YES | — | YES | YES | Active | `name@version`; effective uses maps (`AssemblyEffectiveIR.uses`, ScenaEffectiveIR) |
| `UseIR` | types.py:231–236 | YES | — | — | — | Active | Persona/cluster/assembly uses block |
| `DependencyIR` | types.py:779–813 | YES | — | — | — | Active | Scena/chorus uses; legacy `kind=` ctor alias accepted (L793–813) |
| `ExpansionDependencyIR` | types.py:309–314 | YES | — | YES | — | Active | Near-shape duplicate of `DependencyIR` (overlap O10) |
| `AssemblyRefIR` | types.py:575–581 | YES | — | — | — | Active | Chorus assembly ref (third name-shape variant) |

### 2.3 Graph & routing (8 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `GraphIR` | types.py:292–298 | YES | — | — | YES | Active·RT | Authored graph; consumed by emitter and assembly_executor |
| `EdgeIR` | types.py:239–242 | YES | — | — | YES | Active·RT | — |
| `NodeIR` | types.py:277–289 | YES | — | — | YES | Active·RT | — |
| `GraphDirectiveIR` | types.py:245–249 | YES | — | — | — | Active | — |
| `EventRouteIR` | types.py:252–256 | YES | — | — | — | Active | — |
| `ErrorRouteIR` | types.py:259–262 | YES | — | — | — | Active | — |
| `RoutingIR` | types.py:584–586 | YES | — | — | — | Active | Values wrapper (grammar-anchored) |
| `HookIR` / `SignalIR` | types.py:265–268 / 271–274 | YES | — | — | U | Active | Runtime consumption of hooks/signals **U** |

### 2.4 Governance & definitions (6 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ProfileDefinitionIR` | types.py:327–348 | YES | — | — | YES | Active·RT | Stdlib/registry resolution |
| `PostureDefinitionIR` | types.py:351–372 | YES | — | — | YES | Active·RT | — |
| `GovernanceEnvelopeIR` | types.py:375–411 | — | YES | — | YES | Active·RT | Derived-only; embedded in all 5 Effective roots; consumers: admissibility `isinstance` (chorais/runtime/admissibility? see U-register), replay_harness, envelope |
| `OverrideIR` | types.py:301–306 | YES | — | — | — | Active | Assembly overrides applied at lowering |
| `ExpansionIR` | types.py:317–324 | YES | — | YES | — | Active | Chord-side expansion engine consumers are **test-only** (`chord/expander.py`, `chord/expansion/`) — see seam S8/scena-side expansion is separate |
| `WithBlockIR` | types.py:688–693 | YES | — | — | — | Active | **Not in `__all__`** |

### 2.5 Authored roots (3 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `AssemblyIR` | types.py:414–440 | YES | — | — | — | Active | **DUPLICATE NAME** with `chord/pipeline_v2/assembly_lowering.py:84–102` (different semantics). Producer: `IRBuilder.build_assembly_ir` only |
| `PersonaIR` | types.py:443–466 | YES | — | — | YES | Active·RT | **DUPLICATE NAME** with `assembly_lowering.py:31–53`. Batch K 7-surface contract; hydration produces `RuntimePersona` from PersonaIR/PersonaEffectiveIR (hydration.py:196–292) |
| `ClusterIR` | types.py:469–484 | YES | — | — | — | Active | 1:1 shape mirror of PersonaIR |

### 2.6 Effective roots (5 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `PersonaEffectiveIR` | types.py:487–514 | — | YES | YES | YES | Active·RT | Hydration input (RuntimePersona); produced by effective_builder.py:2188 **and** inheritance.py:154–254 (degraded, test-only) |
| `ClusterEffectiveIR` | types.py:517–533 | — | YES | YES | U | Active | Value-level consumption in hydration **U** |
| `AssemblyEffectiveIR` (was `EffectiveAssemblyIR` — renamed at M.2.1 R-D(c), §14.11) | types.py:536–562 | — | YES | YES | YES | Active·RT | Suffix family alignment (was **prefix** naming inconsistency); input to `GraphNormalizer` |
| `NormalizedGraph` | types.py:565–572 | — | YES | — | YES | Active·RT | **NAME COLLISION** with local class `chorais/runtime/scena_executor.py:121` (own definition, own `__all__` export L2555). `assembly_executor.py:15` imports the chord-IR type and isinstance-checks against it (L217, 532) — two distinct classes, one name |
| `ChorusEffectiveIR` | types.py:838–862 | — | YES | — | — | **Accidental** | `build_scena_effective_ir` calls `build_chorus_effective_ir` and **discards the result** (effective_builder.py:3084–3085); drops `concurrency_determinism`. No production consumer of the returned value |

### 2.7 Value-wrapper family (6 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ProviderConfigIR` | types.py:589–591 | YES | — | — | — | Active | Bare value map — provider identity lives in runtime surfaces (ownership map §4) |
| `MemoryConfigIR` | types.py:594–596 | YES | — | — | — | Active | — |
| `SafetyConfigIR` | types.py:599–601 | YES | — | — | — | Active | — |
| `ExecutionFlagsIR` | types.py:604–606 | YES | — | — | — | Active | — |
| `MetadataIR` | types.py:609–611 | YES | — | — | — | Active | One of 7 metadata surfaces (overlap O8) |
| `StageGovernanceIR` | types.py:710–712 | YES | — | — | — | Active | Metadata wrapper |

### 2.8 Resources / safety / auth authored family (9 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ResourceCategoryIR` | types.py:614–617 | YES | — | — | — | Active | — |
| `ResourcesIR` | types.py:620–622 | YES | — | — | — | Active | — |
| `IngressEntryIR` | types.py:625–628 | YES | — | — | — | Active | — |
| `IngressIR` | types.py:631–633 | YES | — | — | — | Active | — |
| `ArtifactPatternIR` | types.py:636–639 | YES | — | — | — | Active | — |
| `AllowIR` | types.py:642–644 | YES | — | — | — | Active | Twin of DenyIR |
| `DenyIR` | types.py:647–649 | YES | — | — | — | Active | — |
| `RegistryOverlayIR` | types.py:652–654 | YES | — | — | — | Active | — |
| `RunChorusIR` | types.py:657–660 | YES | — | — | — | Active | — |

### 2.9 Stage / invocation / transition family (5 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `InvocationIR` | types.py:663–676 | YES | — | — | YES | Active·RT | J.2/J.3 fields `dsl_name`, `seq`, `logical_tick` (dropped by V2 projection) |
| `TransitionIR` | types.py:679–685 | YES | — | — | — | Active | **Field-identical re-declaration exists**: `RuntimeTransition` (hydration.py:358–369) — import would suffice (duplication register D-8) |
| `StageIR` | types.py:739–776 | YES | — | — | — | Active | Authored stage. 9 representations of "stage" exist lifecycle-wide (overlap O6) |
| `DependencyEdgeIR` | types.py:715–726 | YES | — | — | — | Active | **Not in `__all__`**; typed wait edge, dual representation by design (docstring L717–721); **zero-test risk flag** |
| `ConcurrencyDeterminismIR` | types.py:729–736 | — | YES | — | — | Active | **Not in `__all__`**; SC-1…SC-7 scoring; **zero-test risk flag**; dropped on the chorus effective path (S4) |

### 2.10 Scena family & root container (4 classes)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ScenaIR` | types.py:966–1005 | YES | — | — | — | Active | Authored scena; V2 projection drops extends/origins/implicit_entry/merge_report/conflicts/inheritance_traces |
| `ScenaEffectiveIR` | types.py:931–963 | — | YES | YES | YES | Active·RT | The Effective umbrella; **sole hydration input** (hydration.py:821+); carries `origins` (L936) |
| `ScenaArtifactGraphEffectiveIR` | types.py:923–928 | — | YES | — | — | Active | **Zero-test risk flag** |
| `ChordFileIR` | types.py:1008–1022 | YES | — | — | — | Active | Root container |

### 2.11 Effective mirrors — pure adapter re-typings (11 classes, types.py:865–920)

Field-identical to authored twins except `SafetyEffectiveIR` (drops "Config" from the name). Type-level consumers outside the producer (`effective_builder.py`) and `chord/expansion/engine.py` (test-only): **none**. Runtime reads them **value-level** through `ScenaEffectiveIR` fields, not via the classes.

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ResourceCategoryEffectiveIR` | types.py:865 | — | YES | — | — | Active·AD | Value-level via ScenaEffectiveIR.resources |
| `ResourcesEffectiveIR` | types.py:866–868 | — | YES | — | — | Active·AD | — |
| `ProviderConfigEffectiveIR` | types.py:869–871 | — | YES | — | YES | Active·AD | Hydration reads `ScenaEffectiveIR.providers.values` value-level (hydration.py:821–897) |
| `MemoryConfigEffectiveIR` | types.py:872–874 | — | YES | — | — | Active·AD | **Runtime-orphaned** — hydration drops memory (seam S5) |
| `IngressEntryEffectiveIR` | types.py:875–877 | — | YES | — | — | Active·AD | **Runtime-orphaned** (S5) |
| `IngressEffectiveIR` | types.py:878–880 | — | YES | — | — | Active·AD | **Runtime-orphaned** (S5) |
| `AllowEffectiveIR` | types.py:881–883 | — | YES | — | — | Active·AD | **Runtime-orphaned** (S5) |
| `DenyEffectiveIR` | types.py:884–886 | — | YES | — | — | Active·AD | **Runtime-orphaned** (S5) |
| `RegistryOverlayEffectiveIR` | types.py:887–889 | — | YES | — | — | Active·AD | **Runtime-orphaned** (S5) |
| `RunChorusEffectiveIR` | types.py:890–892 | — | YES | — | — | Active·AD | **Runtime-orphaned** (S5) |
| `SafetyEffectiveIR` | types.py:893–895 | — | YES | — | YES | Active·AD | Naming inconsistency (drops "Config"); value-level hydration consumption |

*Runtime-orphaned count: 5 semantic domains / 6 classes (memory, ingress ×2, allow, deny, run).*

---

## 3. `chord/pipeline_v2/` — Shadow V2 IR Family

**Headline: the V2 pipeline is a broken shadow pipeline.** `compile_scena_ir_v2` (pipeline.py:11–27) is typed `scena_ir: ScenaIR` but its production call sites feed `CanonicalScena` → `AttributeError` at lowering.py:121. Call sites: `chorais/cli/chord_runner.py:198` (blanket except at :120–132 → **every `run()` returns failure**) and `chorais/cli/debug_cli.py:255` (fallback-masked :257–262). `chorais validate` empirically broken (reproduced 2026-09-28). ADR `docs/adr/0078-effective-ir-v2.md` is **"Proposed (Path B B2.3 Design)"** — not ratified.

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `PersonaIR` (twin) | assembly_lowering.py:31–53 | — | — | — | — | **Shadow / Test-only** | Same name, different semantics vs types.py:443–466 (only shared field: `name`). H.1-era metadata record. **Zero production consumers** — 3 test files only (test_assembly_h1_lowering.py:7–17, test_assembly_h2_persona_semantics.py:26–35, test_defaults_registry_h2_integration.py:424–434/451–461). No `__init__` export, no xm8 pins, no goldens |
| `ScenaIRWithPersonaMetadata` | assembly_lowering.py:56–81 | — | — | — | — | Shadow / Test-only | Intermediate lowering record; same consumer profile as the twins |
| `AssemblyIR` (twin) | assembly_lowering.py:84–102 | — | — | — | — | **Shadow / Test-only** | Lowering bundle (personas+scenas+defaults), not assembly IR; shared fields with types.py twin: `name`, `version` only |
| `AssemblyLoweringError` / `PersonaResolutionError` / `ScenaNormalizationError` | assembly_lowering.py:109–121 | — | — | — | — | Active | Error types (ChordParseError subclasses) |
| `PersonaMetadataValidator` | assembly_lowering.py:157–266 | — | — | — | — | Test-only | Whitelist validation; `inject_defaults` TODO stub (:496–519) |
| `ErrorEnvelopeV2` | pipeline_v2/types.py:6–13 | — | — | — | — | Shadow | Overlaps `CanonicalError` ×2 (overlap O11) |
| `DistributedLineageV2` | types.py:16–23 | — | — | — | — | Shadow | — |
| `DeterminismMetadataV2` | types.py:26–31 | — | — | — | — | Shadow | — |
| `PersonaMetadataV2` | types.py:34–38 | — | — | — | — | Shadow | — |
| `CapabilityMetadataV2` | types.py:40–44 | — | — | — | — | Shadow | Provider-binding concept |
| `MetadataV2` | types.py:46–53 | — | — | — | — | Shadow | — |
| `InvocationIRv2` | types.py:56–61 | — | YES | — | — | Shadow | Frozen projection of `InvocationIR`; **drops `dsl_name`, `seq`, `logical_tick`** |
| `TransitionIRv2` | types.py:64–69 | — | YES | — | — | Shadow | Renames `target_stage`→`target_stage_id` |
| `StageIRv2` | types.py:72–79 | — | YES | — | — | Shadow | Drops ~20 G.2/G.3/J.x/dependency/replay fields |
| `ScenaIRv2` | types.py:82–94 | — | YES | — | — | Shadow | Drops extends/origins/implicit_entry/merge_report/conflicts/inheritance_traces; demotes 8 surfaces to `metadata.extra["scena_surfaces"]` (lowering.py:129–144, 313–328) |
| `EffectiveInvocationIRv2` / `EffectiveTransitionIRv2` / `EffectiveStageIRv2` | types.py:97–120 | — | — | — | — | Shadow | **Field-identical to base V2 twins (intra-file duplication)** |
| `EffectiveScenaIRv2` | types.py:123–135 | — | — | — | — | Shadow | Field-identical to `ScenaIRv2` |
| `SemanticInvocationV2` / `SemanticTransitionV2` / `SemanticStageV2` / `SemanticScenaV2` | types.py:138–168 | — | — | — | — | Shadow | Third projection of the stage family |
| `CompilerPipelineV2Result` | types.py:171–177 | — | — | — | — | Shadow | Top-level result; produced only by broken `compile_scena_ir_v2` |
| `SemanticDiagnosticV2` / `SemanticEnforcementReportV2` | pipeline_v2/semantic_enforcement.py:13–28 | — | — | — | — | Test-only | External `enforce_semantic_safety` test-only |
| `CompilerPipelineV2Error` | pipeline_v2/errors.py:31–34 | — | — | — | — | Shadow | — |

**Dead V2 functions (verified):** `compile_scena_ast_v2`, `lower_scena_ast_to_ir_v2`, `deterministic_error_vector`; empty `chord/pipeline_v2/scena_merge.py` (0 bytes); `chord/lowering/inheritance_sanity.py` (dead module).

**Package export note:** `chord/pipeline_v2/__init__.py:1–48` exposes the V2 family publicly — any rename in M.2.1 is API-visible (xm8 manifest currently contains **zero** pipeline_v2 entries).

---

## 4. `chorais/scena/` — Semantic Pipeline (IR-adjacent)

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ScenaAST` (+ `StageAST`, `TransitionAST`, `OverlayAST`, `ExpansionAST`, `MetadataAST`, `VersionAST`) | scena/ast.py:36–176 | — | YES | YES | YES | Active | Bridge surface; built **from** `ScenaEffectiveIR` (`from_effective_ir`, ast.py:208–218); `_to_python_value` typing leak (raw IR objects embed) |
| `ExpandedScena` family | scena/expanded.py:18–170 | — | YES | YES | — | Active | Post-expansion form; plain mappings, no ValueIR typing |
| `CanonicalScena` family (+ `CanonicalStage`, `CanonicalTransition`, `CanonicalMetadata`, `CanonicalVersion`, `CanonicalOrigin`, `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError`) | scena/canonical.py:121–394 | YES (semantic normal form) | — | — | YES | Active·RT | Chain B semantic input to `ExecutablePlanBuilder`; `CanonicalTransition.type` vocabulary: default/conditional/error/always (L353) |
| Canonicalisation passes + `CanonicalisationEngine` | scena/canonicalisation/ | — | YES | — | — | Active | **DEFECT:** `transition_normalisation.py:59` hardcodes `type="default"` ("ExpandedTransition carries no type") — see round-trip-seams defect register |
| `ExecutionPlan` family | scena/compiled.py:248–258 | — | — | — | — | **Shadow (docstring false)** | Docstring claims "only structure consumed by runtime" — **zero production callers**; the real plan is `runtime/executable_plan.py:ExecutablePlan`. **NAME COLLISION** with `chorais/runtime/routing/route_execution_plan.py:68–78` |
| `ExecutionContext` (+ `ExecutionProvenance`, `ExecutionEnvelopeSeal`, `EnvelopeSealingMetadata`, `EvaluatorEnvelopeResult`, `ScenaExecutionEnvelope`, binding trust family) | scena/execution_envelope.py:71–290 | YES (X.8 envelope) | — | — | YES | Active·RT | **`ExecutionContext` NAME COLLISION** with `cognition/engine/contracts.py:76–87` |
| `GovernanceContext` | scena/ingestion.py:37–48 | — | — | — | — | Shadow (name) | **NAME COLLISION** with `cognition/engine/contracts.py:60–68` — entirely different fields |
| `GovernanceValidationError` | scena/execution_envelope.py:67–68 | — | — | — | — | Shadow (name) | Unrelated exception vs effective_builder.py:193–201 |
| `CanonicalError` | scena/canonical.py:267–289 | YES | — | — | YES | Active·RT | **NAME COLLISION** with TypedDict `runtime_classes.py:159–164` (same 5-field concept, different type system) |
| `NormalizedGraph` (local) | runtime/scena_executor.py:121 | — | — | — | YES | Shadow (name) | Own definition; collides with chord/ir/types.py:565 — see §2.6 |

---

## 5. `chorais/runtime/` — Hydration & Execution Surfaces

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `RuntimeScena` | hydration.py:400–498 | — | YES | — | YES | Active·RT | Chain A hydration output; `to_canonical_dict` (L465–498); feeds the 7 determinism hashes |
| `RuntimeStage` | hydration.py:378–389 | — | YES | — | YES | Active·RT | Reduced StageIR |
| `RuntimeTransition` | hydration.py:358–369 | — | — | — | YES | **Legacy (re-declaration)** | Field-identical to `TransitionIR` (types.py:679–685) — M.2.1 candidate: import TransitionIR |
| `RuntimePersona` | hydration.py:196–292 | — | YES | — | YES | Active·RT | `overrides["_conflicts"]` never hydrated (docstring L203–207) |
| `RuntimePersonaContext` / `RuntimeSafetyGuard` / `RuntimeResourceHandle` | hydration.py:294–351 | — | YES | — | YES | Active·RT | **`safety_posture="default"` hardcoded (hydration.py:971); entry_stage default :1099** |
| `HydrationLogEntry` | hydration.py:154–165 | — | YES | — | YES | Active·RT | Carries `provenance` — legitimate provenance seam (ownership map §9) |
| `RuntimeProviderInstance` | hydration.py:177–188 | — | YES | — | YES | Active·RT | Hydrated provider; docstring: "not an IR descriptor" |
| `PredicateIR` | runtime/executable_plan.py:24–34 | YES (runtime normal form) | YES | — | YES | Active·RT | Vocabulary: always/conditional/error/never (L21). **Receives stranded kinds from canonicalisation** (defect register) |
| `ExecutableTransition` | executable_plan.py:42–56 | YES | YES | — | YES | Active·RT | Overlaps `Transition` (runtime_classes.py:424–435) — policy vs graph split |
| `StagePolicy` / `ToolPolicy` | executable_plan.py:68–86 / 89–105 | YES | — | — | YES | Active·RT | — |
| `ExecutablePlan` (+ `ExecutableStage`, `Transition`, `PersonaRuntimeContext`, `CapabilityProfile`, `RuntimeClock`, `RuntimeState`, tool/result types, `NextStep`, `StageResult`) | executable_plan.py + runtime_classes.py:151–609 | YES (runtime plan) | YES | — | YES | Active·RT | Real execution plan. `executable_plan.provider_registry` field **never read — dead** |
| `ProviderRef` | runtime_classes.py:325–332 | YES (runtime identity) | — | — | YES | Active·RT | — |
| `ProviderResponse` (runtime_classes) | runtime_classes.py:599–609 | — | — | — | YES | Active (X.8) | **NAME COLLISION** with `providers/models.py:177–187` (active) — two ProviderResponse classes |
| `RuntimeGovernanceMetadata` | runtime_classes.py:296–305 | — | — | — | YES | Active·RT | — |
| `RuntimeLoopV2Request` / `RuntimeLoopV2Result` / `RuntimeLoopV2Error` | runtime_loop_v2.py:77–98, 69–74 | — | — | — | — | **Test-only** | All `Mapping[str, Any]` — untyped loop contract |
| `ExecutionEnvelope` (+ `EnvelopeHydrationLogEntry`) | runtime/envelope.py:79–90, 56–67 | YES (chain A output) | YES | — | YES | Active·RT | `provider_resolution_hash` (envelope.py:105–109, 558–571) — digest-bearing, re-baseline inventory for M.2.1 |
| Provider binding V1 family (`ProviderRegistryRecordV1`, `ProviderBindingEnvelopeV1`, `ProviderBindingResultV1`, `DefaultProviderBindingV1`, `ProviderBindingErrorV1`) | provider_binding_v1.py:28–111 | YES (binding authority) | — | — | YES | Active·RT | `ProviderRegistryRecordV1` has a field-identical twin: `ProviderRegistryEntry` (provider_backed_tools.py:46–52) |
| `ProvenanceBundle` (provenance_chain.py) | provenance_chain.py:43–591 | YES (runtime provenance) | — | — | YES | Active·RT | **NAME COLLISION** with `runtime/routing/route_provenance.py:65–76` |
| Certification family (`CertificationProvenanceEntry`, `CertificationProvenanceChain`, `ProvenanceEnricher`) | provenance_certification.py:13–164 | — | — | — | — | Test-only (enricher) | Chain types active; `ProvenanceEnricher` test-only |
| `RuntimeTraceEvent` + `runtime_trace_schema.json` | runtime_classes.py:151–156; runtime_trace_schema.json:1–86 | YES (trace schema) | — | — | YES | Active·RT | Batch-L relocated schema |
| `IntakeContractErrorV2` / `ReplayModeErrorV2` | runtime_loop_v2.py:764–781 | — | — | — | — | Test-only | — |

---

## 6. `chorais/natos/` — Transport Containers (Not IR)

**Classification verdict (evidence):** natos envelopes carry identity/versioning fields (`envelope_version`, `fragment_versions`, `trace_hash`/`trace_id`, `natos_version`) and governance status blocks, but do **not** restate IR semantics structurally — `payload`/`runtime_result` are opaque `Dict[str, Any]`. They are **transport containers, not IR surfaces**.

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `NatosEnvelopeKind` | natos_envelope.py:24–33 | YES | — | — | YES | Active·RT | 8 families |
| `NatosEnvelopeType` (v1) | natos_envelope.py:36–99 | YES | — | — | YES | Active·RT | ~40 members — **DUPLICATE NAME** with v2 |
| `NatosEnvelopeType` (v2) | natos_envelope_v2.py:32–43 | — | — | — | YES | **Shadow (enum re-declaration)** | 10 members, divergent set; silent divergence risk |
| `HydrationMode` / `HydrationPolicy` | natos_envelope.py:102–106, 145–151 | YES | — | — | YES | Active·RT | — |
| `NatosFragment` | natos_envelope.py:113–138 | YES | — | — | YES | Active·RT | Fragment kinds mirror IR surface *names* as untyped data |
| `NatosEnvelope` | natos_envelope.py:158–404 | YES (transport) | — | — | YES | Active·RT | Canonical hash L230–236; `"deterministic": True` hardcoded :196 (assertion, not measurement) |
| `LLMProvider` / `MeshMetadata` / `SystemMetadata` / `GovernanceMetadata` | natos_envelope_v2.py:49–130 | YES (transport) | — | — | YES | Active·RT | — |
| `NatosEnvelopeV2` | natos_envelope_v2.py:137–371 | YES (transport) | — | — | YES | Active·RT | Embeds `runtime_result` + `governance` serialized shadows |

---

## 7. `cognition/` — Cognition Engine Carriers

**Headline: cognition owns NO IR.** All cognition-related semantic carriers are projections, adapters, or dict envelopes. Per C-Q1: **map-and-extend only — no CognitionIR creation**.

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `PersonaModel` | cognition/engine/contracts.py:19–30 | YES (engine boundary contract) | — | — | YES | Active·RT | `cognition: Mapping[str, Any]` — **typing lost** at `chord_adapter._map_fields` (chord_adapter.py:24–25) via private `_value_ir_to_primitive` (pipeline_v2/lowering.py:39–54; **private cross-package import** at chord_adapter.py:17). `weights` hardcoded `{"base": 1.0}` — no chord IR counterpart |
| `ClusterModel` | cognition/engine/contracts.py:37–48 | YES (engine boundary) | — | — | YES | Active·RT | Loaded via `cluster/model.py:26–70` |
| `GovernanceContext` (cognition) | cognition/engine/contracts.py:60–68 | YES (cognition) | — | — | YES | Active | **NAME COLLISION** with scena/ingestion.py:37–48 |
| `ExecutionContext` (cognition) | cognition/engine/contracts.py:76–87 | YES (cognition) | — | — | YES | Active | **NAME COLLISION** with scena/execution_envelope.py:71–92 |
| `DeterministicTraceEngine` | cognition/engine/ | — | — | — | YES | Active·RT | Only runtime-state structure cognition owns (hash chain) |
| Cognition dict envelopes (run/explain/inspect payloads) | cognition/ | — | YES | — | — | Active | Untyped dict envelopes |
| `ParsedReference` | cognition/registry/resolve.py:24–29 | — | — | — | — | Active | 6th uses/dependency name-shape variant (overlap O10) |
| `resolve` materialization path | cognition/registry/resolve.py:281,285 | — | YES | — | YES | Active·RT | Only live engine attach path today |
| `dispatcher.py` provider stack | cognition/provider/dispatcher.py:16–70 | — | — | — | YES | Active | **Bypasses all three ProviderRegistries** — hardcoded if/elif dispatch, zero `chorais.providers` imports (verified 2026-09-28) |
| Engine stubs | cognition/engine/__init__.py | — | — | — | — | Test-only | **35 `NotImplementedError` stubs** (docs say 34 — drift) |
| `runtime_orchestration/` | cognition/runtime_orchestration/ (45 files) | — | — | — | — | **Orphaned** | No production attach path |

---

## 8. `chorais/providers/` & `chorais/execution/` — Provider Surfaces

| Surface | Location | Canonical | Derived | Transitional | Runtime | Status | Notes |
|---|---|---|---|---|---|---|---|
| `ProviderConfigIR` | chord/ir/types.py:589–591 | YES (authored config map) | — | — | — | Active | — |
| `ProviderConfigEffectiveIR` | types.py:869–871 | — | YES | — | YES | Active·AD | Hydration input (value-level) |
| `ProviderRegistry` (R1 — ABC) | execution/registry.py:125–135 | — | — | YES | YES | **Legacy** | Sync/mock engines; deprecated by migration contract (:270–277) |
| `ProviderRegistry` (R2 — hub-backed) | providers/registry.py:57–67 | YES (runtime registry) | — | — | YES | Active·RT | Canonical backend+capability registry |
| `ProviderRegistry` (R3 — versions) | providers/version_negotiation.py:205–215 | — | — | — | — | **Dead** | Sole importer: `tests/phase8b9_integration_tests.py:30–33` |
| `ProviderRegistryEntry` | providers/provider_backed_tools.py:46–52 | — | — | — | YES | **Legacy (twin)** | Field-identical to `ProviderRegistryRecordV1` |
| `ProviderBindingEnvelopeV1` / `ProviderBindingResultV1` / `DefaultProviderBindingV1` / `ProviderBindingErrorV1` | provider_binding_v1.py:62–111 | YES | — | — | YES | Active·RT | Call-time binding authority; built from workspace metadata (provider_adapter.py:223–255) — **disjoint population** from hydration instances |
| `ProviderResponse` (providers) | providers/models.py:177–187 | YES | — | — | YES | Active·RT | vs runtime_classes.py:599–609 twin (X.8) |
| `RuntimeProviderInstance` | runtime/hydration.py:177–188 | — | YES | — | YES | Active·RT | Hydration population |
| Cognition `LLMClient` dispatchers | cognition/provider/* | — | — | — | YES | Active | Registry bypass (§7) |

**Digest-bearing surfaces (M.2.1 re-baseline inventory):** `provider_resolution_hash` (envelope.py:105–109, 558–571; replay reuses), X.8.1.N sealing hashes "provider:" keys (execution_envelope.py:1117–1121), chorus canon hash, API freeze x140, hub snapshot x117, guard tests x464/x454.

---

## 9. Name-Collision Index (cross-cutting)

| # | Name | Sites | Classification |
|---|---|---|---|
| NC-1 | `PersonaIR` | chord/ir/types.py:443 vs pipeline_v2/assembly_lowering.py:31 | Distinct-semantics-same-name (worst class) |
| NC-2 | `AssemblyIR` | chord/ir/types.py:414 vs assembly_lowering.py:84 | Distinct-semantics-same-name |
| NC-3 | `NormalizedGraph` | chord/ir/types.py:565 vs runtime/scena_executor.py:121 (own class, own export) | Distinct classes; isinstance-mismatch potential via assembly_executor.py:15,217,532 |
| NC-4 | `ProviderRegistry` | execution/registry.py:125 / providers/registry.py:57 / providers/version_negotiation.py:205 | Same name, three roles; R3 dead |
| NC-5 | `ProviderResponse` | providers/models.py:177 vs runtime_classes.py:599 | Same concept, two type systems |
| NC-6 | `ExecutionPlan` | scena/compiled.py:248 vs runtime/routing/route_execution_plan.py:68 | Distinct concepts |
| NC-7 | `ProvenanceBundle` | runtime/replay_contract.py:290–299 vs runtime/routing/route_provenance.py:65–76 | Distinct concepts |
| NC-8 | `GovernanceContext` | scena/ingestion.py:37 vs cognition/engine/contracts.py:60 | Distinct-semantics-same-name |
| NC-9 | `ExecutionContext` | scena/execution_envelope.py:71 vs cognition/engine/contracts.py:76 | Distinct lifecycles |
| NC-10 | `CanonicalError` | scena/canonical.py:267 vs runtime_classes.py:159 | Same concept, dataclass vs TypedDict |
| NC-11 | `ProviderRegistryEntry` ≈ `ProviderRegistryRecordV1` | provider_backed_tools.py:46 vs provider_binding_v1.py:28 | Field-identical twin |
| NC-12 | `GovernanceValidationError` | effective_builder.py:193 vs scena/execution_envelope.py:67 | Name-only overlap |
| NC-13 | `TransitionIR` ≡ `RuntimeTransition` | types.py:679 vs hydration.py:358 | Field-identical re-declaration |

---

## 10. Unknown Register

| # | Unknown | Impact | Resolution path |
|---|---|---|---|
| U-1 | Whether the broken `chorais validate` / `chord_runner.run()` V2 wiring is known/ratified Path B behaviour or an unratified defect (ADR 0078 = "Proposed") | Gates M.2.1 P2 decision (repair vs retire) | Tech-lead ruling at M-S7 |
| U-2 | Runtime consumption of `HookIR`/`SignalIR` beyond authored lowering | M.2.1 retirement-safety for these types | Targeted grep during M.2.1 |
| U-3 | `ClusterEffectiveIR` value-level consumption breadth in hydration | Affects mirror-consolidation shape | Targeted grep during M.2.1 |
| U-4 | `GovernanceEnvelopeIR` consumer list detail (admissibility/replay_harness/envelope — file anchors partially unverified) | M.2.1 P4 envelope handling | Targeted grep during M.2.1 |
| U-5 | Whether `filter_evaluator.py`/`filter_registry.py`/`pipe_registry.py` hold any further IR-adjacent entities (marked UNKNOWN-detail in M.0) | Matrix completeness | M.2.1 sweep |

---

## 11. Matrix Totals

| Family | Surfaces | Active | Active·RT | Adapter | Shadow/Name-twin | Legacy | Dead | Accidental | Test-only |
|---|---|---|---|---|---|---|---|---|---|
| chord/ir/types.py | 78 + 1 alias | 51 | 12 | 11 | — | 1 (PipeCallIR) | 1 (AsBlockIR) | 1 (ChorusEffectiveIR) | — |
| pipeline_v2 | 24 + dead fns | 3 (errors) | — | — | 19 | — | 3 fns + 2 modules | — | 2 |
| chorais/scena | 20+ | 12 | 6 | — | 4 (name) | — | — | — | — |
| chorais/runtime | 30+ | 14 | 12 | — | 2 (name) | 2 (twin/re-decl) | 1 field | — | 4 |
| natos | 9 | 8 | — | — | 1 (enum) | — | — | — | — |
| cognition | 10 | 6 | 4 | — | 2 (name) | — | — | — | 2 |
| providers/execution | 10 | 5 | 4 | — | 1 (twin) | 2 | 1 (R3) | — | — |

*(Counts are family-level approximations for scanning; the row tables above are the authority.)*

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — M.2.0 M-S7 review