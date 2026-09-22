# Scena Inheritance (Batch H.3)

## Overview
Batch H.3 introduces first-class scena inheritance (`extends`) natively into the Chord DSL. A child scena can extend a parent scena, inheriting all its stages, metadata, and bindings.

## Syntax
```chord
scena > ChildFlow@1.0 extends ParentFlow@1.0 {
    stage A > parallel {}
}
```

## Semantics
- **Stages**: Inherited from parent. Child overrides parent by name. Child adds new stages.
- **Metadata**: Inherited and deep-merged. Child values override parent values.
- **Bindings**: Providers, memory, safety, and persona bindings are inherited and can be overridden.
- **Merge Order**: Deterministic resolution order: Parent -> First Fragment -> Second Fragment -> Child Additions.
- **Conflict Detection**: Circular inheritance, missing parent, and mismatched stage types are detected and raise `ScenaMergeError`.
