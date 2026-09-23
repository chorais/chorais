# Persona `imports` vs `uses`

**Audience:** End users of the Chord language
**Tranche:** Batch K — Persona Grammar Hardening
**Status:** K.1 — Approved grammar forms (Batch K)

---

## Overview

When you write a persona in Chord, you can pull in other personas in two different ways:
`imports` and `uses`. They look similar, but they do **very different things**.

- **`imports`** is about *seeing* other personas' metadata.
- **`uses`** is about *adopting* other personas' behaviour.

You will almost always want both, but for different reasons. This page explains the
difference so you pick the right one.

---

## What `imports` does

`imports` is **static**, **compile-time**, and **non-behavioural**. It only makes another
persona's **metadata visible** to the current persona. It does not change how the current
persona runs.

Importing a persona lets the compiler and runtime:

- allow **inheritance** from it,
- allow **overrides** against it,
- resolve **capabilities** it declares,
- propagate its **governance envelope**,
- run **conflict detection** against it.

Importing a persona does **NOT** attach any of its behaviour to the current persona. It
does not bring in cognition behaviour, config behaviour, IO schema, hooks, epistemic
operations, memory model, or consensus behaviour.

### Syntax

```chord
persona > Analyst@1.0 {
    imports {
        persona Shared@1.0
        persona Reviewer@2.0
    }
}
```

---

## What `uses` does

`uses` is **behavioural**, **runtime-affecting**, and **execution-linked**. It attaches
another persona's behaviour to the current persona. When the current persona runs, it
behaves like the used persona.

Using a persona attaches:

- reasoning modality,
- epistemic operations,
- hooks,
- memory model,
- consensus behaviour,
- IO schema,
- metadata requirements.

### Syntax

```chord
persona > Analyst@1.0 {
    uses {
        cognition Analyst@1.0
        config Analyst@1.0
    }
}
```

---

## Why they are different

The short version:

| | `imports` | `uses` |
|---|---|---|
| Kind | static, compile-time | behavioural, runtime |
| Effect | metadata visibility only | attaches behaviour |
| Enables | inheritance, overrides, capability resolution, governance propagation, conflict detection | reasoning, epistemic ops, hooks, memory, IO schema, consensus |
| Changes runtime behaviour? | No | Yes |

`imports` answers *"what can I see and build on?"*
`uses` answers *"how do I behave when I run?"*

They are **not synonyms** and must not be collapsed into one construct. The compiler and
runtime treat them differently, and so should you.

---

## When to use each

- Use **`imports`** when you want to **build on** another persona — inherit from it,
  override it, resolve its capabilities, or let its governance envelope flow through.
- Use **`uses`** when you want the current persona to **behave like** another persona —
  adopt its reasoning, hooks, memory, IO schema, or consensus behaviour.

A common pattern is to do both: import a base persona so you can inherit and override it,
and use a persona whose behaviour you want to adopt.

---

## Examples

### Example 1: Import for inheritance + override

```chord
persona > Analyst@1.0 {
    imports {
        persona BasePersona@1.0
    }
    inheritance {
        extends BasePersona@1.0
    }
    overrides {
        override BasePersona@1.0 {
            config { governance { max_stages 50 } }
        }
    }
}
```

Here `imports` makes `BasePersona@1.0` visible so you can inherit from it and override it.

### Example 2: Use for behaviour

```chord
persona > Analyst@1.0 {
    uses {
        cognition Analyst@1.0
        config Analyst@1.0
    }
}
```

Here `uses` makes the current persona behave like `Analyst@1.0` at runtime.

---

## Lowering / raising behaviour

- **Lowering** maps `imports` to `PersonaIR.imports`. `uses` is a **compile-time
  composition directive**: `uses cognition X@Y` merges the cognition of X@Y into
  `PersonaIR.cognition`, and `uses config X@Y` merges the config of X@Y into
  `PersonaIR.config`. If both are present, both are merged — **transitively** (if the
  used persona itself uses another, you get the fully merged result) and in
  **declaration order**. On conflict, persona override semantics apply and the
  conflict is recorded in a compiler-internal reserved namespace
  (`PersonaIR.overrides["_conflicts"]`).
- There is **no `PersonaIR.uses` field** — `uses` is not stored as metadata.
- **Raising** (round-tripping) preserves the distinction for `imports`: an `imports`
  block stays an `imports` block. A `uses` block is **not** reconstructed — the raised
  persona is the **fully resolved persona** (merged cognition/config), so what you get
  back is plain, self-contained persona syntax.
- Uses-conflict records live in the compiler-internal `_conflicts` namespace and are
  never written back into your chord file.

> **Note:** name@version references in `imports`, `inheritance`, `uses`, and `overrides`
> are **unquoted** (e.g. `persona Shared@1.0`, `extends BasePersona@1.0`). Only
> `capabilities { requires "X" }` and `visibility { scope "public" }` use quoted string
> literals.

---

## What round-trips: metadata provenance

Round-tripping (lowering then raising) is defined over metadata that *you* wrote:

| Metadata class | What it means | Round-trip behaviour |
|---|---|---|
| **Authored** | Written by you in the persona file | Always raised back |
| **Derived** | Computed deterministically by the compiler (e.g. cognition/config merged from `uses`) | Raised when safe and non-sensitive |
| **Injected** | Added by the system — registry, organisational policy, security posture, environment bindings, tenant metadata, capability gating | Never raised, never shown in your file |

`identity`, `governance`, and `compatibility` fields you author inside `config { }` are
preserved and raised back into `config { }`. Injected metadata is excluded from
round-trip determinism entirely, so it cannot leak into your chord files.

---

## Runtime behaviour

- **`imports`** affects inheritance, override resolution, capability resolution,
  governance envelope propagation, and conflict detection — metadata only.
- **`uses`** affects persona runtime behaviour, epistemic operations, hooks, memory, IO
  schema, metadata requirements, and consensus behaviour — through the **merged**
  cognition/config fields. There is no separate `uses` field at runtime.

Runtime determinism and replay metadata operate on the merged fields, so a replay reflects
exactly which personas were imported and which were used.

---

## `scope` and `capability` are ordinary words

`scope` and `capability` are **not reserved keywords** in Chord. They are ordinary
identifiers, so you can keep using them as map keys or field names anywhere in your
chord files (for example `scope: "session"` inside a `memory` block, or
`capability: "sm90"` inside a resources block).

They only take on a special meaning **inside a persona block**, and only in these two
places:

```chord
persona > Analyst@1.0 {
    visibility {
        scope "public"      // 'scope' here means visibility scope
    }
    capabilities {
        requires "risk-analysis"   // 'requires' here means a capability requirement
    }
}
```

Because they are contextual, the compiler validates them in these positions rather than
reserving them globally. This keeps existing chord files working unchanged.

## Related

- [Persona Grammar Hardening Specification](../../design/persona/Batch-K-Persona-Grammar-Hardening-Spec.md)
- [ADR-0090: Unified Persona Grammar](../../adr/ADR-0090-unified-persona-grammar.md)
