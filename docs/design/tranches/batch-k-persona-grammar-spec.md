# Batch K: Persona Grammar Unification & Lowering Specification

## 1. Overview
Batch K is the full Persona Grammar Hardening tranche. It unifies execution personas (assembly-local) and cognition personas (standalone) under a single grammar model, introduces native inheritance, visibility scoping, composition, and strict capability enforcement at the language level.

## 2. Grammar Updates (EBNF & ANTLR)

### 2.1 Native Inheritance & Overrides
Introduce `extends` natively in the parser for Personas:
```chord
persona ChildPersona@1.0 extends ParentPersona@1.0 {
    override temperament { precision: 0.9 }
}
```

### 2.2 Visibility and Imports
Introduce `public`/`private` modifiers and `import` semantics:
```chord
import persona Analyst@1.0

public persona MasterAgent@1.0 { ... }
private persona HelperAgent@1.0 { ... }
```

### 2.3 Persona Composition
Introduce `uses` inside personas to build composite agents:
```chord
persona CompositeAgent@1.0 {
    uses cognition Analyst@1.0
    uses config SupportAgent@1.0
}
```

### 2.4 Capability Requirements in Scenas
Update Scena Stage grammar to natively require capabilities:
```chord
stage SearchWeb {
    requires capability: "web-search"
}
```

## 3. Conflict Detection
The lowering pipeline must detect:
1.  **Metadata Conflicts:** Clashing types between parent and child.
2.  **Capability Conflicts:** A composite persona lacking required capabilities of its parts.
3.  **Inheritance Conflicts:** Circular inheritance loops.
4.  **Visibility Conflicts:** A public assembly attempting to export a private persona.

## 4. Pipeline Requirements
1.  **AST Generation:** Update `chord/parser/ast.py` to support all new grammar features.
2.  **Lowering:** Parse cognition + config personas, merge them deterministically, validate schemas, and produce a unified `PersonaIR`.
3.  **Integration:** Integrate the new `PersonaIR` into the existing `EffectiveIR`.
4.  **Raising:** Ensure the raising engine can round-trip `import`, `extends`, `public`/`private`, and `requires` statements with 100% determinism.

## 5. Registry Binding Rules
*   **Registration:** How standalone cognition personas are registered and hashed.
*   **Resolution:** How assemblies resolve `import persona X@1.0` against the local `~/.chorais/` registry vs the global registry.
*   **Scoping:** Guaranteeing private personas remain local to the assembly and are not leaked during registry sync.
