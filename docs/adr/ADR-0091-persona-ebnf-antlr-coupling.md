# ADR-0091: Persona EBNF/ANTLR Coupling

**Status:** Accepted (Batch K) — K.1: grammar forms approved AND applied; EBNF/ANTLR file changes signed off — **Batch K FINALIZED** (k7 closure baseline, 2026-09-24)
**Date:** 2026-09-22
**Anchor:** DECOR-X.8.5 (Governance Provenance Model)
**Tranche:** Batch K — Persona Grammar Hardening & Persona Lowering
**Related:** [ADR-0090: Unified Persona Grammar](./ADR-0090-unified-persona-grammar.md)

---

## Context

The Chord grammar is defined as a **coupled contract pair**:

- `spec/chord.ebnf` — the frozen human-readable grammar contract (X.M.1).
- `chord/grammar/Chord.g4` — the frozen executable ANTLR4 grammar contract.

`docs/spec/chord/chord-ebnf-frozen.md` (X.M.1) requires explicit approval and drift-report
recording before modifying either file. Batch K is the first tranche permitted to modify
persona grammar, and the unified persona grammar (ADR-0090) requires changes to both files.

Since X.M.1, the language has had to evolve toward Release Candidate. The grammar change
gate is therefore **dependent on the level of changes required**: approval is granted by
the tranche preamble (Batch K is authorized to modify persona grammar) or by challenging
the change and requesting clarification.

## Decision

Update `spec/chord.ebnf` and `chord/grammar/Chord.g4` **as a coupled pair** to introduce
the unified persona grammar, keeping both files in lock-step. Each specific grammar change
is surfaced for user sign-off before implementation.

### EBNF (draft)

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
UsesBlock
                 ::= "uses" _ "{" _ { UsesField _ } "}" ;
UsesField
                 ::= ( "cognition" | "config" ) _ NameWithVersion ;
```

### ANTLR4 (draft)

```antlr
personaDecl : PERSONA GT nameWithVersion personaBody ;
personaBody : LBRACE personaFieldList RBRACE ;
personaFieldList : (personaField)* ;
personaField
    : cognitionBlock | configBlock | inheritanceBlock | visibilityBlock
    | importsBlock | usesBlock | overridesBlock | capabilitiesBlock ;
```

### Coupling Rules

- Both files MUST be updated in the same change; neither may drift ahead of the other.
- The parser behavior in `chord/parser/ast.py` is the semantic tie-breaker.
- Old persona syntax (`persona > cognition` / `persona > config`) MUST remain parseable
  (deprecated, not removed).
- Grammar changes MUST be recorded in the drift report before implementation.

### `uses` Lowering Semantics (Addendum 4, amended by Addendum 7)

- `uses` is a **compile-time behavioural composition directive**, not metadata.
- `uses cognition X@Y` lowers into `PersonaIR.cognition` (merged); `uses config X@Y`
  lowers into `PersonaIR.config` (merged); on conflict, apply persona override semantics
  and record conflict metadata under the reserved namespace `overrides["_conflicts"]`
  (Addendum 7 §3). `_conflicts` is internal-only and MUST NOT be raised.
- **Merge is TRANSITIVE and ORDERED** (Addendum 7 §5): A uses B and B uses C → A
  receives merged(B, C); merge order follows declaration order. Deterministic.
- There is **NO `PersonaIR.uses` field**.
- **Raising does NOT reconstruct `uses`** (Addendum 7 §4 supersedes Addendum 4 §3): the
  fully resolved persona — merged `cognition` and merged `config` — is emitted.
- name@version references are **unquoted** (e.g. `persona Shared@1.0`, `extends
  BasePersona@1.0`, `override BasePersona@1.0 { ... }`). Only `capabilities { requires
  "X" }` and `visibility { scope "public" }` use quoted string literals.

### `scope` / `capability` Contextual Keywords (Addendum 5)

- `scope` and `capability` are **NOT reserved tokens**; they remain `IDENTIFIER`
  tokens globally.
- `visibility { scope "public" }` parses `scope` as an `IDENTIFIER` (validated at
  AST/IR level).
- `capabilities { requires "X" }` drops the `capability` keyword entirely.
- This avoids colliding with existing chord files that use `scope`/`capability` as
  map keys or identifiers.

### Field Extraction Source (Addendum 7 §1)

- `identity`, `governance`, and `compatibility` are extracted **exclusively from
  `config { }`** in unified persona syntax; never from `cognition { }`.
- `profile` may be extracted from either block.

### Persona Metadata Provenance Model (Addendum 6)

Persona metadata is classified as **AUTHORED** (written by the persona author),
**DERIVED** (deterministically computed — merged cognition/config from `uses`,
inherited governance, capability propagation, non-sensitive conflict results, bundle
synthesis), or **INJECTED** (system-added: registry, organizational policy, security
posture, environment bindings, tenant metadata, capability gating).

Round-trip rules: AUTHORED MUST be raised; DERIVED MAY be raised if safe and
non-sensitive; INJECTED MUST NOT be raised and is excluded from round-trip determinism.
Lowering tags metadata with provenance; raising emits AUTHORED + safe DERIVED only.
The IR representation (ValueIR provenance tag vs namespace partition) is documented;
implementation is deferred to K.5/K.6.

**K.2 schema-level note:** the representation decision stands (ValueIR provenance tag,
ruling P-3). K.2 schema-locked `PersonaIR` and `PersonaEffectiveIR` such that no further
schema change is needed when tagging lands: tags attach at `ValueIR`, propagate into the
`PersonaIR` dicts and the `PersonaEffectiveIR.persona_*` envelope mirrors via deep copy,
and raising filters on the tag. The envelope mirrors never carry injected metadata.

**K.5/K.6 delivery note:** provenance tagging is now implemented on `ValueIR`
(compile-time in-memory tag, `compare=False`/`repr=False`, default `authored`).
Grammar surfaces are unchanged — the tag is invisible to EBNF/ANTLR4 and to all
canonical serialization forms. Lowering tags uses-merge values, `_conflicts`
records, profile-sourced envelope blocks and posture defaults as DERIVED
(K.5-Q1); raising and runtime hydration strip INJECTED entries at the three
persona exits only (K.5-Q3). Delivery record: spec §10.5 and ADR-0090.

## Consequences

- **Positive:** EBNF ↔ ANTLR4 stay aligned; unified grammar is parseable; old syntax
  remains functional; drift between the two grammar sources is prevented.
- **Negative:** Requires coordinated edits to two files plus parser regeneration;
  requires drift-report recording; requires user sign-off per change.
- **Risk:** Parser regeneration may surface unrelated grammar drift (as seen in Batch H
  with the `timeout` keyword).

## Alternatives Considered

1. **Update only ANTLR4, leave EBNF frozen.** Rejected: violates the coupled-pair contract
   and would create EBNF↔ANTLR4 drift.
2. **Update only EBNF, leave ANTLR4 frozen.** Rejected: parser would not accept the new
   grammar.

## Batch K Closure

**Status: Batch K FINALIZED** — closure-stamped 2026-09-24 against the k7
full-suite baseline (99.7% pass, 0 timeouts, 0 errors, zero persona-scope
residuals; `testsuite-k7.json` is the authoritative closure baseline;
session log §18).

- **Provenance tagging is fully implemented and stable** (K.5/K.6): the tag
  is invisible to EBNF/ANTLR4 and to all canonical serialization forms — no
  grammar-surface drift; deterministic round-trip (`raise₂ == raise₁`)
  validated across the k4–k7 runs.
- The EBNF/ANTLR4 coupled pair is in lock-step at the post-freeze unified
  persona grammar; the grammar change gate is CLOSED to further modification
  outside a successor tranche ruling.
- Successor work (domain remediation, replay reference contract decision,
  remaining k7 failure buckets) is chartered in the successor tranche
  charter:
  [HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md](../../conversation_history/HITL-3/Batch-K/HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md).

## References

- `spec/chord.ebnf`
- `chord/grammar/Chord.g4`
- `chord/parser/ast.py`
- `docs/spec/chord/chord-ebnf-frozen.md` (X.M.1 freeze + change gate)
- `docs/design/persona/Batch-K-Persona-Grammar-Hardening-Spec.md`
- `docs/adr/ADR-0090-unified-persona-grammar.md`
- Successor tranche charter: `conversation_history/HITL-3/Batch-K/HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md`
