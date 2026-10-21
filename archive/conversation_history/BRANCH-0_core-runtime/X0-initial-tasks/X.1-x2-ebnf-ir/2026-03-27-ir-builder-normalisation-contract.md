# 🎼 **IR Builder Normalisation Contract (Authoritative Specification)**

**Date:** March 27, 2026  
**Status:** Binding for all Task 2 tickets  
**Purpose:** Semantic glue between EBNF syntax, AST parser output, and IR dataclasses

This contract defines how the AST → IR Builder must interpret, normalise, and transform syntactic constructs from the Chord EBNF into canonical IR dataclasses. It ensures predictable IR, consistent semantics, and clean separation of concerns for future-proofing the execution engine.

---

## ⭐ **1. Root File Normalisation**

### Requirement  
The EBNF defines:
```
ChordFile ::= { TopLevelDecl }
```

The builder must produce:
```python
ChordFileIR {
    personas: dict[str, PersonaIR]
    clusters: dict[str, ClusterIR]
    assemblies: dict[str, AssemblyIR]
}
```

### Rules  
- Multiple declarations of the same name/version → allowed (later validation handles conflicts).  
- Order does not matter.  
- Unknown top-level declarations → error.

---

## ⭐ **2. Persona & Cluster Normalisation**

### Requirement  
The EBNF distinguishes:

- `persona > cognition`
- `persona > config`
- `cluster > cognition`
- `cluster > config`

The IR must preserve this distinction:

```python
PersonaIR { cognition, config }
ClusterIR { cognition, config }
```

### Rules  
- Do **not** merge cognition + config (Effective IR handles this).  
- Missing cognition or config is allowed.  
- Field maps must be converted via `convert_value`.

---

## ⭐ **3. MapEntry Normalisation**

The EBNF allows multiple syntactic forms:

```
key value
key: value
a.b.c: value
key ref value
key -> target
key id -> target
```

### Canonical IR form  
All map entries must become:

```python
MapIR(entries: dict[str, ValueIR])
```

### Normalisation Rules  
- **Dotted keys** → flatten to `"a.b.c"` (string key).  
- **Arrow forms (`a -> b`)** →  
  - key = `"a"`  
  - value = `StringIR("b")`  
- **Reference-based keys** → stringify the reference path.  
- **Duplicate keys** → last one wins (validation later).  
- **Ordering is not preserved**.

---

## ⭐ **4. Interpolation Normalisation**

EBNF supports:

```
${ref}
${ref:format}
{{ref}}
```

### Canonical IR  
Use:

```python
InterpolationIR { reference: ReferenceIR, format: str | None }
InterpolatedStringIR { parts: list[str | InterpolationIR] }
```

### Rules  
- `${foo.bar:json}` → format `"json"`  
- `${foo.bar}` → format `None`  
- `{{foo.bar}}` → format `None`  
- Literal segments must be preserved exactly.  
- References inside heredocs must also be extracted.

---

## ⭐ **5. Heredoc Normalisation**

EBNF heredocs include:

- tag  
- RAW prefix  
- terminator  
- body content  

### Canonical IR  
```python
HeredocIR {
    tag: str | None
    raw: bool
    terminator: str
    content: str
    interpolations: list[ReferenceIR] | None
}
```

### Rules  
- Preserve content exactly (no trimming).  
- Extract interpolations unless `raw=True`.  
- Terminator must match exactly.

---

## ⭐ **6. Node Normalisation**

Nodes may contain:

- known blocks (`args`, `routing`, `providers`, `models`, `execution`, `memory`)  
- arbitrary blocks (`Identifier { ... }`)  

### Canonical IR  
```python
NodeIR {
    id: str
    using: str | NameVersionRef
    args, routing, providers, models, execution, memory: dict[str, ValueIR]
    generic_blocks: dict[str, dict[str, ValueIR]]
    hooks: dict[str, HookIR]
    signals: dict[str, SignalIR]
}
```

### Rules  
- Known blocks → structured fields.  
- Unknown blocks → `generic_blocks`.  
- `using` may be alias or NameWithVersion — do **not** resolve yet.  
- Missing blocks → empty dicts.

---

## ⭐ **7. Graph Normalisation**

The EBNF expresses graph directives generically:

```
Identifier [Reference] Map
```

But IR has typed structures:

- `GraphDirectiveIR`
- `EventRouteIR`
- `ErrorRouteIR`

### Rules  
- Directives named `on event.*` → `EventRouteIR`  
- Directives named `on_error` → `ErrorRouteIR`  
- All others → `GraphDirectiveIR`  
- Do not validate node existence yet.

---

## ⭐ **8. Assembly Node Merging**

EBNF allows nodes in two places:

- `graph { node ... }`
- `nodes { node ... }`

### Rules  
1. If a node appears in both → error (validation later).  
2. If only in graph → accept.  
3. If only in nodes block → accept.  
4. If both blocks exist → merge into a single `nodes` dict.  
5. Graph edges referencing unknown nodes → allowed (validation later).

---

## ⭐ **9. Uses Normalisation**

EBNF:

```
persona Name@Version as alias
cluster Name@Version as alias
```

### Canonical IR  
```python
UseIR { kind, name, version, alias }
```

### Rules  
- Do not resolve alias → NameVersionRef yet.  
- Preserve declaration order.

---

## ⭐ **10. Override Normalisation**

EBNF supports:

- `Name@Version { ... }`
- `persona writer { ... }`
- `cluster debate { ... }`

### Canonical IR  
```python
OverrideIR {
    target_kind: "persona" | "cluster" | None
    target_name: str
    target_version: str | None
    fields: dict[str, ValueIR]
}
```

### Rules  
- Do not apply overrides yet.  
- Do not resolve target yet.

---

## ⭐ **11. No Validation in Task 2**

The IRBuilder must **not**:

- check for missing nodes  
- check for missing references  
- check for duplicate uses  
- check for invalid overrides  
- check for graph cycles  

Validation is Task 3.

---

## ⭐ **12. No Resolution in Task 2**

The IRBuilder must **not**:

- resolve references  
- resolve aliases  
- resolve NameVersionRef  
- merge persona/cluster cognition/config  
- apply overrides  
- normalise graph execution order  

Resolution is Task 4 and Task 5.

---

## 🎼 **Binding Promise**

This contract is the authoritative specification for how the AST → IR Builder must behave.  
It ensures:

- ✅ predictable IR  
- ✅ consistent semantics  
- ✅ clean separation of concerns  
- ✅ future-proofing for the execution engine  

**All Task 2 tickets must adhere to this contract.**
