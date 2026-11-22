# ECOS-F:4:V-01 — D-3 Typed Reference Integrity Assessment

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective

Verify for every typed-reference declaration that:

```
Declared Target  =  Generated Target  =  Runtime Validation Target
```

with no unresolved divergence, and that fixture-based reference validation exercises the enforcement.

## 2. Three-Way Equality

**Declared = Generated (D-1 evidence).** The V-01 field reconciliation (D-1 §3) compared every `typed_targets` list in the register against the generated registry `TypedTargets` field-by-field, across all 426 fields: **0 target mismatches**. Every typed-target field's declared target set equals its generated target set exactly.

**Generated = Runtime (by construction + independent verification).** The runtime validator consumes the same registry data: `validateReference` (gen file L1722–1732) enforces IR-4 — a reference's `target_class` must be a member of the field's `TypedTargets` slice — reading that slice from the generated registry entry that was verified equal to the register. There is no second, independent target table anywhere in the runtime that could diverge.

**Conclusion:** the three surfaces are equal — the register and the runtime share a single target authority (the generated registry), and that registry was independently verified equal to the register under non-sampled review.

## 3. Enforcement Breadth

- Typed-target fields: 74 across the realised population (124 declared edge instances, 98 distinct directed edges — D-2 §2).
- Runtime rule: IR-4 target-class restriction, plus IR-3 embedding prohibition and the reference-shape rule (mapping form for `RecordReference`, sequence form for `RecordReferenceSet`).

## 4. Fixture Evidence

The certification corpus exercises typed-reference rejection directly:

| Fixture family | Count | Coverage |
|---|---|---|
| `ref-untyped` negatives | 20 | One per typed-target class carrying reference fields |
| `ref-wrong-type` negatives | 20 | Target class outside `TypedTargets` |
| `ref-embedding` negatives | 20 | IR-3 inline embedding |
| `ref-null` negatives | 17 | The 17 classes with exactly-one typed references |
| `fa-relationship-min-count` | 1 | The sole `two-or-more` field (`MinCount: 2`) |

Plus the 8-document live composite corpus (D-2 §3): wrong-type and embedding compositions rejected live through the validator; cycle-bearing compositions admitted.

## 5. FABRIC Typed-Target Surface

The sole FABRIC-family typed edge, FABRIC-FF-C → FABRIC-FF-B, uses qualified identifiers on machine surfaces per D-FAB-1..D-FAB-3, and FABRIC-FF-A is targeted by 0 edges (verified in D-2 §2.1) — the determined-no-derivation class is unreachable through the typed-reference surface as well as absent from generation.

## 6. Findings

- 0 unresolved divergences between declared, generated and runtime targets.
- 0 typed-reference declarations lacking runtime enforcement.
- 0 typed-target fields lacking fixture-based rejection evidence, beyond the ref-null/ref-untyped/ref-wrong-type/ref-embedding families already covering every reference-bearing realised class.

## 7. Acceptance Criteria Relationship

V-03 carries no dedicated acceptance criteria in the commission boundary; it contributes directly to AC-6, AC-7 (reference-network analysis), AC-21 (register-to-code verification) and the D-8 determination.

## 8. Completion-Statement Contribution

Typed-reference integrity is verified three ways — register-to-registry equality (non-sampled), single-authority runtime consumption, and live rejection evidence — with zero divergence. This assessment feeds D-8.
