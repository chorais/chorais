# Assembly Inheritance (Batch H.3)

## Overview
Assembly inheritance mirrors scena inheritance. A child assembly can inherit the configuration, metadata, graph, and bindings of a parent assembly.

## Syntax
```chord
assembly ChildAssembly@1.0 extends BaseAssembly@1.0 {
    metadata {
        tier: "support"
    }
}
```

## Resolution
Assembly inheritance is handled natively within `assembly_lowering.py` (which processes `AssemblyIR`). It leverages the `extends` field captured directly from the AST.
