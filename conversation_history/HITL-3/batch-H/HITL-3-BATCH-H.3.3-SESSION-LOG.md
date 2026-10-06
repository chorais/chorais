# HITL-3 Batch H.3.3: Inheritance Visibility, Origin Propagation & Raising Determinism

**Date:** 2026-09-18
**Phase:** H.3.3

## Completion Status
Completed Phase H.3.3. Origin tracking, conflict visibility, and deterministic merge reporting have been successfully implemented across all relevant IR boundaries. The test suite passes 100% (61/61 + 3 new H.3.3 native tests).

## Deviations from Prompt
- **Stage/Transition Types:** Instead of appending origin data to `StageEffectiveIR` and `TransitionEffectiveIR`, which do not exist in the codebase, `origin` metadata was attached to the native `StageIR` and `TransitionIR` nodes used directly within `ScenaEffectiveIR`.
- **Assembly Type Naming:** Adhered to the `EffectiveAssemblyIR` class naming from the actual codebase instead of `AssemblyEffectiveIR`.
- **Conflict Emitting vs Exceptions:** To fulfill the constraint that EffectiveIR *must expose* a structured list of conflict objects, `ScenaMerger` now appends errors like `SCENA_INHERITANCE_METADATA_TYPE_MISMATCH` to a `conflicts` list on `ScenaIR` instead of raising an immediate `ScenaMergeError` exception. (Fatal errors like cycles or missing parents remain exceptions to prevent infinite loops).
- **Test File Fidelity:** We omitted monkey patches and fully deferred to the `DefaultsRegistry` and valid AST shapes. Our integration tests define valid profiles, choruses, assemblies, and run blocks natively within the Chord strings to avoid circumventing `EffectiveIRBuilder` validations.

## Origin Propagation & Governance Introspection
We successfully propagated `origins: dict[str, str]` across:
- `ScenaIR` / `ScenaEffectiveIR`
- `EffectiveAssemblyIR`

And `origin: str | None` across:
- `StageIR`
- `TransitionIR`

Governance tools can now deterministically query exactly where any configuration block, default value, or Stage invocation originated from (e.g., `"metadata.timeout" -> "extends:BaseFlow@1.0"` vs. `"metadata.owner" -> "fragment:0"`). 

## Conflict & Trace Visibility
The `ScenaEffectiveIR` schema was updated to explicitly serialize and include:
- `conflicts: List[Dict]`: Exposes deep type-mismatches across overridden layers.
- `inheritance_traces: List[Dict]`: Tracks explicit override relationships (e.g., `{from_path: "extends:Parent", to_path: "fragment:0", reason: "override"}`).
- `merge_report: Dict`: Emits the deterministic ordering structure (`parent_chain`, `fragment_order`, and `override_map`).

## Deterministic Raising Guarantees
- The `extends` field natively passes through the parsing boundary and back into Chord reconstruction perfectly.
- Deep copies executed during Scena Merging ensure no pointers duplicate or modify parent configurations unexpectedly.
- Output deterministic stages, invocations, blocks, and transitions guarantee round-trip semantic equality (`chord → IR → EffectiveIR → chord`).

## Future Readiness
- **Batch I (Runtime Hydration):** Full capability to evaluate execution traces back to individual fragments or default configurations using the newly tracked `origins` dictionary.
- **Batch J (Concurrency):** `ScenaEffectiveIR` scopes remain purely isolated via value-passing deep-copies.
- **Batch K (Persona Grammar Unification):** Remains isolated and deferred. Persona grammar changes will safely bridge the existing `extends` patterns implemented across `ScenaEffectiveIR` and `EffectiveAssemblyIR`.
