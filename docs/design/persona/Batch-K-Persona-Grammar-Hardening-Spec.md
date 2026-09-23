# Batch K — Persona Grammar Hardening Specification

**Session:** `HITL-3-BATCH-K-PERSONA-GRAMMAR-HARDENING-PERSONA-LOWERING`
**Phase:** K.1 (Persona Grammar Hardening Specification) — design artifact
**Date:** 2026-09-22
**Status:** 🟢 K.1 IN PROGRESS — GRAMMAR FORMS APPROVED AND APPLIED; EBNF/ANTLR FILE CHANGES SIGNED OFF
**Anchor:** DECOR-X.8.5 (Governance Provenance Model)
**Lineage:** Successor to Batch J (Governance Compliance & Drift Audit)

---

## 1. Purpose

Define the **unified persona grammar** for Batch K. This is the first tranche permitted
to modify persona grammar. The unified grammar unifies execution personas and cognition
personas under a single grammar and IR model, while keeping the existing (old) persona
syntax functional and deprecated.

This document is the **grammar-first** specification (methodology K.1). It is the
authoritative design source for the PersonaIR schema (K.2), lowering/raising (K.3), and
runtime/envelope integration (K.4).

---

## 2. Binding Constraints (from Clarification Addenda)

The following are authoritative and supersede any prior assumptions:

1. **`PersonaCognitionIR` / `PersonaConfigIR` DO NOT EXIST.** The existing `PersonaIR`
   is the canonical unified IR. GC MUST NOT introduce or attempt to wrap these classes.
2. **Unification extends `PersonaIR`** with new fields — it does NOT introduce new IR
   types. `cognition`/`config` remain `dict[str, ValueIR]`.
3. **Unified grammar lowers into the existing `PersonaIR`.**
4. **Old syntax is lifted, not replaced** — `persona > cognition` / `persona > config`
   remain functional and are marked deprecated; unified syntax is raised on round-trip.
5. **Runtime consumes `PersonaIR` exclusively.**
6. **Tests are migrated, not rewritten.**
7. **`ClusterIR` follows the same strategy** in ECOS.
8. **Grammar changes require user sign-off** before modifying `spec/chord.ebnf` and
   `Chord.g4`.
9. **`imports` and `uses` are semantically distinct** (Addendum 3):
   - `imports` is **static / compile-time / non-behavioural** — metadata visibility only
     (enables inheritance, overrides, capability resolution, governance envelope
     propagation, conflict detection). It does NOT attach cognition/config behaviour, IO
     schema, hooks, epistemic operations, memory model, or consensus behaviour.
   - `uses` is **behavioural / runtime-affecting / execution-linked** — attaches reasoning
     modality, epistemic operations, hooks, memory model, consensus behaviour, IO schema,
     and metadata requirements.
   - GC MUST NOT collapse, synonymize, or remove either construct.
10. **`PersonaIR.uses` is REMOVED** (Addendum 4). There is NO `uses` IR field. `uses` is a
    **compile-time behavioural composition directive**, not metadata. It lowers into
    `PersonaIR.cognition` / `PersonaIR.config` (merged) and, on conflict, records conflict
    metadata under the reserved namespace `overrides["_conflicts"]` (Addendum 7 §3;
    composite keys such as `Base@1.0:governance` are prohibited). **Raising emits the
    fully resolved persona — merged cognition/config — with NO `uses` reconstruction**
    (Addendum 7 §4, superseding Addendum 4 §3). Runtime hydration sees only merged
    fields.

11. **name@version references are unquoted (Option A).** In `imports`, `inheritance`,
    `uses`, and `overrides`, references are written unquoted (e.g. `persona Shared@1.0`,
    `extends BasePersona@1.0`, `override BasePersona@1.0 { ... }`). Only
    `capabilities { requires "X" }` and `visibility { scope "public" }` use quoted string
    literals. The grammar is the source of truth; raising emits unquoted references.
12. **`scope` and `capability` are NOT reserved tokens** (Addendum 5). They remain
    `IDENTIFIER` tokens globally and are **contextual keywords only within persona
    grammar blocks**. `visibility { scope "public" }` parses `scope` as an
    `IDENTIFIER` (validated at AST/IR level); `capabilities { requires "X" }` drops
    the `capability` keyword entirely. This avoids colliding with existing chord
    files that use `scope`/`capability` as map keys or identifiers.
13. **Persona metadata provenance (Addendum 6).** Persona metadata is AUTHORED,
    DERIVED, or INJECTED. AUTHORED MUST be raised; DERIVED MAY be raised if safe and
    non-sensitive; INJECTED MUST NOT be raised and is excluded from round-trip
    determinism. Documentation-only in K.1 — implementation deferred to K.5/K.6
    (§10).
14. **Consolidated clarifications (Addendum 7).** `identity`/`governance`/
    `compatibility` are extracted from `config { }` only (`profile` from either);
    they are raised back into `config { }` gated by provenance; uses-conflicts are
    recorded under the reserved namespace `overrides["_conflicts"]` (never raised;
    composite keys such as `Base@1.0:governance` are prohibited); raising emits the
    **fully resolved persona** with NO `uses` reconstruction (supersedes Addendum 4
    §3); uses merge is TRANSITIVE and ORDERED (declaration order); deprecation
    diagnostics for old persona syntax ship in K.1 at parser/IR level; runtime
    hydration changes are K.4-only; `ClusterIR` gains the new fields in K.1 with
    cluster grammar unification deferred to ECOS.

---

## 3. Current Persona Grammar Surface (Baseline)

### 3.1 EBNF (`spec/chord.ebnf`)

```ebnf
PersonaCognitionDecl
                 ::= "persona" _ ">" _ "cognition" _ NameWithVersion _ PersonaCognitionBody ;
PersonaCognitionBody
                 ::= "{" _ PersonaCognitionFieldList _ "}" ;
PersonaCognitionFieldList
                 ::= { PersonaCognitionField _ } ;
PersonaCognitionField
                 ::= DescriptionField | ProfileField | ReasoningModalityField
                   | CognitivePrioritiesField | WeightingPreferencesField
                   | TemperamentField | SignatureHierarchyField | ComposabilityField
                   | WeightsField | InheritanceRulesField ;

PersonaConfigDecl
                 ::= "persona" _ ">" _ "config" _ NameWithVersion _ PersonaConfigBody ;
PersonaConfigBody
                 ::= "{" _ PersonaConfigFieldList _ "}" ;
PersonaConfigFieldList
                 ::= { PersonaConfigField _ } ;
PersonaConfigField
                 ::= ProfileField | UseProfileField | IdentityField | GovernanceField
                   | CompatibilityField | IoMultiplicityField | MetadataRequirementsField
                   | MetadataPropagationField | IoSchemaField | HooksField ;
```

### 3.2 ANTLR4 (`chord/grammar/Chord.g4`)

```antlr
personaCognitionDecl : PERSONA GT COGNITION nameWithVersion personaCognitionBody ;
personaCognitionBody : LBRACE personaCognitionFieldList RBRACE ;
personaCognitionFieldList : (personaCognitionField)* ;
personaCognitionField : descriptionField | profileField ;

personaConfigDecl : PERSONA GT CONFIG nameWithVersion personaConfigBody ;
personaConfigBody : LBRACE personaConfigFieldList RBRACE ;
personaConfigFieldList : (personaConfigField)* ;
personaConfigField : profileField | useProfileField ;
```

### 3.3 Current IR (`chord/ir/types.py`)

```python
class PersonaIR:
    name: str
    version: str
    cognition: dict[str, ValueIR]
    config: dict[str, ValueIR]
    profile: str | None = None
    profile_refs: list[str] = field(default_factory=list)
    identity: dict[str, ValueIR] = field(default_factory=dict)
    governance: dict[str, ValueIR] = field(default_factory=dict)
    compatibility: dict[str, ValueIR] = field(default_factory=dict)
```

`ClusterIR` mirrors this shape exactly.

### 3.4 Gap Analysis (K.0 summary)

| Capability | Current state | Gap |
|---|---|---|
| Persona Grammar Unification | Split `cognition` / `config` declarations | No unified `persona > X { }` form |
| Persona Inheritance | `InheritanceRulesField` exists in cognition; no native grammar | No native `inheritance { }` block |
| Persona Visibility | None | No `visibility { }` block |
| Persona Imports | None | No `imports { }` block |
| Persona Composition | `uses` exists at assembly level | No `uses cognition` / `uses config` |
| Persona Capability Requirements | Capability model exists (ECOS) | No `requires capability "X"` |
| Persona Override Semantics | `OverrideIR` exists at assembly level | No persona-level `overrides { }` |
| Persona Conflict Detection | Partial (assembly/scena) | No persona grammar+IR+runtime conflict detection |

---

## 4. Unified Persona Grammar (Approved)

### 4.1 Approved Syntax

```chord
persona > Analyst@1.0 {
    cognition {
        description: "Analyst persona"
        profile: "analyst-core"
    }
    config {
        identity { ... }
        governance { ... }
        compatibility { ... }
    }
    inheritance {
        extends BasePersona@1.0
    }
    visibility {
        scope "public"          // public | private
    }
    imports {
        persona Shared@1.0
        persona Reviewer@2.0
    }
    uses {
        cognition Analyst@1.0
        config Analyst@1.0
    }
    overrides {
        override BasePersona@1.0 { ... }
    }
    capabilities {
        requires "risk-analysis"          // capability keyword dropped (contextual)
    }
}
```

> **Note (Addendum 3):** `imports` and `uses` are semantically distinct. `imports` is
> static/compile-time/non-behavioural (metadata visibility only); `uses` is
> behavioural/runtime-affecting/execution-linked. They MUST NOT be collapsed or treated as
> synonyms. See `docs/user/chord/persona-imports-vs-uses.md`.
>
> **Grammar-drift correction (K.1):** the hardened grammar requires COLON after
> `description` and `profile` (`descriptionField : DESCRIPTION COLON stringValue`,
> `profileField : PROFILE COLON STRING_LITERAL` in `Chord.g4`). Earlier drafts of this
> section used colon-less forms; they no longer parse and have been corrected above.

### 4.2 EBNF Change Proposal (draft — pending sign-off)

> The grammar forms in §4.1 are **approved**. The following EBNF/ANTLR4 change proposals
> are the concrete edits to `spec/chord.ebnf` and `Chord.g4` that will be applied **only
> after explicit sign-off** for each change.

```ebnf
PersonaDecl
                 ::= "persona" _ ">" _ NameWithVersion _ PersonaBody ;
PersonaBody
                 ::= "{" _ PersonaFieldList _ "}" ;
PersonaFieldList
                 ::= { PersonaField _ } ;
PersonaField
                 ::= CognitionBlock | ConfigBlock | InheritanceBlock
                   | VisibilityBlock | ImportsBlock | UsesBlock | OverridesBlock
                   | CapabilitiesBlock ;
CognitionBlock
                 ::= "cognition" _ "{" _ PersonaCognitionFieldList _ "}" ;
ConfigBlock
                 ::= "config" _ "{" _ PersonaConfigFieldList _ "}" ;
InheritanceBlock
                 ::= "inheritance" _ "{" _ { InheritanceField _ } "}" ;
VisibilityBlock
                 ::= "visibility" _ "{" _ Identifier _ StringLiteral _ "}" ;   // scope is contextual Identifier
ImportsBlock
                 ::= "imports" _ "{" _ { ImportField _ } "}" ;
UsesBlock
                 ::= "uses" _ "{" _ { UsesField _ } "}" ;
OverridesBlock
                 ::= "overrides" _ "{" _ { OverrideField _ } "}" ;
CapabilitiesBlock
                 ::= "capabilities" _ "{" _ { "requires" _ StringLiteral _ } "}" ;   // capability keyword dropped
ImportField
                 ::= "persona" _ NameWithVersion ;
UsesField
                 ::= ( "cognition" | "config" ) _ NameWithVersion ;
```

### 4.3 ANTLR4 Change Proposal (draft — pending sign-off)

```antlr
personaDecl : PERSONA GT nameWithVersion personaBody ;
personaBody : LBRACE personaFieldList RBRACE ;
personaFieldList : (personaField)* ;
personaField
    : cognitionBlock | configBlock | inheritanceBlock | visibilityBlock
    | importsBlock | usesBlock | overridesBlock | capabilitiesBlock ;

personaVisibilityBody   : LBRACE IDENTIFIER STRING_LITERAL RBRACE ;   // scope is contextual IDENTIFIER
personaCapabilitiesBody : LBRACE (REQUIRES STRING_LITERAL)* RBRACE ;  // capability keyword dropped
```

---

## 5. Lowering Semantics (K.3)

### 5.1 Unified → PersonaIR

```python
PersonaIR(
    name="Analyst",
    version="1.0",
    cognition=<dict[str, ValueIR]>,   # from cognition { } + merged uses cognition
    config=<dict[str, ValueIR]>,      # from config { } + merged uses config
    inheritance=<dict[str, ValueIR]>, # from inheritance { }
    visibility=<dict[str, ValueIR]>,  # from visibility { }
    imports=<dict[str, ValueIR]>,     # from imports { }  (static, metadata visibility only)
    overrides=<dict[str, ValueIR]>,   # from overrides { } + conflict metadata
    capabilities=<dict[str, ValueIR]>,# from capabilities { }
)
```

> **There is NO `PersonaIR.uses` field (Addendum 4).** `uses` is a compile-time
> behavioural composition directive, not metadata.

**Lowering mapping (Addendum 3 + Addendum 4 + Addendum 7):**

- `imports` → `PersonaIR.imports` (static, non-behavioural).
- `uses cognition X@Y` → merge the cognition dict of persona X@Y into
  `PersonaIR.cognition`.
- `uses config X@Y` → merge the config dict of persona X@Y into `PersonaIR.config`.
- If both are present, both are merged.
- **Merge is TRANSITIVE and ORDERED** (Addendum 7 §5): A uses B and B uses C → A
  receives merged(B, C); merge order follows declaration order. Deterministic.
- On conflict, apply persona override semantics and record conflict metadata under
  the reserved namespace `overrides["_conflicts"]` (Addendum 7 §3). Composite keys
  such as `Base@1.0:governance` are prohibited. `_conflicts` is internal-only and
  MUST NOT be raised.
- **Extraction source (Addendum 7 §1):** `identity`, `governance`, and
  `compatibility` are extracted EXCLUSIVELY from `config { }`; never from
  `cognition { }`. `profile` may be extracted from either block; when both declare
  it, config wins (rule P-1 — CONFIRMED by user, session log §8.7; implemented in
  K.1: extraction pops cognition's profile only when config lacks one).
- Raising emits the **fully resolved persona** (merged cognition/config); `uses` is
  NOT reconstructed (Addendum 7 §4).

### 5.2 Old Syntax → PersonaIR (lifted, not replaced)

```python
# persona > cognition Analyst@1.0 { ... }
# persona > config Analyst@1.0 { ... }
PersonaIR(
    name="Analyst",
    version="1.0",
    cognition=<dict>,   # from persona > cognition
    config=<dict>,      # from persona > config
)
```

Old syntax is marked **deprecated** but remains functional. Round-tripping raises
**unified** syntax. Deprecation diagnostics for `persona > cognition X@Y` /
`persona > config X@Y` are emitted in K.1 at parser/IR level (Addendum 7 §6).

### 5.3 Determinism

- Lowering is deterministic: same input → same `PersonaIR`.
- Inheritance is deterministic and conflict-resolved.
- Imports are resolved deterministically.
- Overrides are validated and conflict-resolved.

---

## 6. Raising Semantics (K.3)

- `PersonaIR` → unified `persona > X { cognition { } config { } ... }` syntax.
- Old-syntax inputs raise to unified syntax (round-trip normalization).
- `identity`, `governance`, and `compatibility` are raised back into the `config { }`
  block (Addendum 7 §2), gated by the provenance model (Addendum 6, §10).
- **No `uses` reconstruction** (Addendum 7 §4, superseding Addendum 4 §3): raising
  emits the fully resolved persona — merged `cognition`, merged `config`.
- Uses-conflict metadata recorded under `overrides["_conflicts"]` is internal-only
  and MUST NOT be raised (Addendum 7 §3).
- Round-trip determinism is defined over **AUTHORED + safe DERIVED** metadata only
  (Addendum 6 §10.2); INJECTED metadata is excluded from round-trip analysis and
  MUST NOT be raised. Registry/org/security posture metadata MUST NOT be surfaced.

---

## 7. Runtime & Envelope Integration (K.4)

- Runtime hydration consumes `PersonaIR` exclusively.
- `PersonaRuntimeContext` is derived from `PersonaIR`.
- Attach to `PersonaIR`:
  - persona governance envelopes,
  - persona determinism metadata,
  - persona replay metadata,
  - persona drift metadata,
  - persona capability envelopes,
  - persona override envelopes.

### 7.1 Runtime Distinction (Addendum 3 + Addendum 4)

- **`imports`** affect inheritance, override resolution, capability resolution, governance
  envelope propagation, and conflict detection — **metadata visibility only**.
- **`uses`** affect persona runtime behaviour, epistemic operations, hooks, memory, IO
  schema, metadata requirements, and consensus behaviour — **behavioural composition**.
- Runtime hydration sees the **merged** cognition/config fields; it does NOT see a separate
  `uses` field. `uses` affects runtime behaviour only through merged fields.
- Determinism, replay, and drift detection operate on the **merged** fields.
- `uses` is a **compile-time composition directive**, NOT runtime metadata (Addendum 4).

---

## 8. Cluster Unification (ECOS)

`ClusterIR` mirrors `PersonaIR`. Apply the same strategy:

- extend `ClusterIR` with new fields,
- preserve `cognition`/`config` dicts,
- deprecate old syntax,
- introduce unified cluster grammar,
- migrate runtime and tests.

---

## 9. Grammar Change Gate

Batch K is explicitly authorized to modify persona grammar. Each specific grammar change
to `spec/chord.ebnf` and `Chord.g4` MUST be surfaced for user sign-off before
implementation. This document is the draft for that sign-off.

### 9.1 K.1 Implementation Scope (Confirmed)

Phase K.1 implements the unified persona grammar surface defined in ADR-0090 and this
spec, subject to the clarification addenda in §8 of the session log. In K.1, GC:

- updates the unified persona grammar in this design spec (done — §4),
- prepares the EBNF/ANTLR4 change proposals (done — §4.2, §4.3; grammar files NOT yet
  modified),
- updates lowering/raising logic in this design spec (done — §5, §6),
- updates runtime hydration design notes (done — §7),
- updates ADR-0090 and ADR-0091 with final grammar forms,
- updates end-user documentation in `docs/user/chord/persona-imports-vs-uses.md`.
- emits deprecation diagnostics for old persona syntax in K.1, at parser/IR level
  (Addendum 7 §6).
- defers runtime hydration changes to Phase K.4 (Addendum 7 §7).
- extends `ClusterIR` with the new Batch K fields in K.1; defers cluster grammar
  unification to ECOS (Addendum 7 §8, Addendum 2 §7).

**Grammar gate:** MUST NOT modify `spec/chord.ebnf` or `Chord.g4` until explicit sign-off
is given for each grammar change.

---

## 10. Persona Metadata Provenance Model (Addendum 6)

Documentation-only in K.1. Implementation (provenance tagging + selective raising) is
deferred to K.5/K.6.

### 10.1 Provenance Classes

| Class | Definition | Examples | Raising rule |
|---|---|---|---|
| **AUTHORED** | Explicitly written by the persona author inside the persona file | authored identity, governance, compatibility, profile, cognition, config fields | MUST be raised |
| **DERIVED** | Computed deterministically from authored metadata, composition, inheritance, overrides, capability resolution, or persona bundles | merged cognition/config from `uses { }`; inherited governance; capability propagation; non-sensitive conflict-resolution results; bundle synthesis | MAY be raised if safe and non-sensitive |
| **INJECTED** | Added by the system from registry, organizational policy, security posture, environment bindings, or capability gating | org governance overlays; security posture metadata; registry-internal identifiers; environment bindings; tenant metadata; capability gating rules | MUST NOT be raised |

### 10.2 Round-Trip Rules (binding)

- AUTHORED metadata MUST be raised.
- DERIVED metadata MAY be raised if safe and non-sensitive.
- INJECTED metadata MUST NOT be raised.
- Round-trip determinism is defined over AUTHORED + safe DERIVED metadata only.
- Round-trip analysis ignores INJECTED metadata entirely.

### 10.3 IR Representation (deferred to K.5/K.6)

- **Option P-1 — ValueIR provenance tag:**
  `provenance: "authored" | "derived" | "injected"` on `ValueIR`.
- **Option P-2 — namespace-based:**
  `identity { authored: { ... } derived: { ... } _system: { ... } }` where `_system`
  holds injected metadata and is never raised.

**DECIDED (user ruling P-3, session log §8.7):** the ValueIR provenance tag
(Option P-1) is the preferred representation; the namespace pattern (Option P-2)
remains available as a secondary pattern if needed. Implementation is still
deferred to K.5/K.6 — this K.1 phase records the decision only.

### 10.4 Raising/Lowering Implications (binding when implemented)

- Lowering MUST tag metadata with provenance.
- Raising MUST emit AUTHORED + safe DERIVED metadata only.
- Raising MUST NOT emit INJECTED metadata.
- Round-trip MUST ignore INJECTED metadata entirely.

---

## 11. References

- `governance/concurrency/concurrency-determinism-contract.md`
- `governance/concurrency/concurrency-determinism-model.md`
- `governance/concurrency/concurrency-ir-extension-implementation-report.md`
- `governance/concurrency/concurrency-ir-grammar-extension-design.md`
- `governance/concurrency/concurrency-ir-grammar-surface-inventory.md`
- `docs/governance/*` (evaluator, registry, federation, capability, lifecycle, metadata,
  drift, replay, canonicalization, governance envelope specs)
- `chord/ir/types.py` (existing `PersonaIR`, `ClusterIR`, `PersonaEffectiveIR`)
- `chord/grammar/Chord.g4` (existing persona grammar)
- `spec/chord.ebnf` (existing persona grammar)
- `docs/spec/chord/chord-ebnf-frozen.md` (X.M.1 freeze + change gate)
- `docs/spec/chord/chord-persona-capabilities.md` (X.10.2 capability model)
- `docs/spec/chord/chord-persona-registry.md`
- `docs/spec/chord/chord-persona-bundles.md`
- `chorais/runtime/context.py` (`PersonaRuntimeContext`, `PersonaRuntimeContextBuilder`)

---

**Prepared By:** GC (Governance Compiler)
**For:** Calum (tech lead oversight)
**Status:** K.1 IN PROGRESS — grammar applied & signed off; Addenda 6–7 recorded; K.1 lowering/raising fixes pending implementation
