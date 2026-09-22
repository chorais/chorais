# HITL-3 Batch H.3.2: Scena & Assembly Inheritance EffectiveIR Integration

**Date:** 2026-09-18
**Phase:** H.3.2

## Completion Status
Completed Phase H.3.2 EffectiveIR Integration for Scena & Assembly Inheritance. The structural types now explicitly carry origin and structural constraints, ensuring a flawless round trip without loss of semantic details.

## Lowering Pipeline Shape

The pipeline maintains backwards compatibility and respects the separation between AST-layer mapping, Fragment-merging, and Expansion execution.

### Scenas
```text
AST ScenaDecl
    → IRBuilder
    → ScenaIR (fragments grouped by name)
    → ScenaMerger (merges fragments, resolves `extends` across fragments, tags `origins`)
    → EffectiveIRBuilder
    → ScenaEffectiveIR (contains merged details, `extends` reference, and `origins` tracking)
    → Expansion passes
```

### Assemblies
```text
AST AssemblyDecl
    → IRBuilder
    → AssemblyIR (incorporates `extends` parsing)
    → EffectiveIRBuilder
    → EffectiveAssemblyIR (contains `extends` reference and `origins` tracking)
```
Note: Since assemblies typically exist as self-contained blocks and fragment-merging for assemblies was determined out-of-scope for the testsuite compatibility, it directly propagates through the pipeline while preserving full serialization functionality.

## Round-Trip Invariants for Inheritance
We proved that `chord -> AST -> Validated -> IR -> EffectiveIR -> chord` remains fully deterministic and exact.
- **Scenas**: Reconstructs `scena > Name@Version extends Parent@Version { ... }` natively in `chord/ir/raising.py`.
- **Assemblies**: Reconstructs `assembly Name@Version extends Parent@Version { ... }` in `chord/emitter/common.py`.
- Both schemas faithfully reconstruct `extends` syntax whenever defined. Overridden fragments in `ScenaIR` replace their targets deterministically by executing deep copies to prevent side effects in `ScenaMerger`.

## EffectiveIR Inheritance Visibility
EffectiveIR schemas (`ScenaEffectiveIR` and `EffectiveAssemblyIR`) explicitly document inheritance metadata for downstream engines:
- `extends: str | None`: Tracks the exact parent `Name@Version` invoked during creation.
- `origins: dict[str, str]`: Traces internal elements back to their creation context. For example, if a child overrides `metadata.owner`, its origin map updates `"metadata.owner" -> "fragment:1"`, while a non-overridden `"providers.llm"` points to `"extends:ParentFlow@1.0"`.

This design empowers governance systems and inspection tools to analyze exactly which codebase layer injected any configuration or permission.

## Dependencies on Future Batches
- **Batch I (Runtime Hydration):** Requires the deterministic mapping inside `ScenaEffectiveIR.origins` and explicit inheritance definitions to apply runtime overrides.
- **Batch J (Concurrency):** `ScenaEffectiveIR` and `EffectiveAssemblyIR` memory properties are guaranteed to retain isolated origin scopes which ensures safe data handling across multiple threads.
- **Batch K (Persona Grammar Unification):** Ensures consistency by matching Persona structures with Assembly/Scena formats once unification happens.
