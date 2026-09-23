# ADR-0090: Unified Persona Grammar

**Status:** Accepted (Batch K) — K.1: grammar forms approved AND applied; EBNF/ANTLR file changes signed off
**Date:** 2026-09-22
**Anchor:** DECOR-X.8.5 (Governance Provenance Model)
**Tranche:** Batch K — Persona Grammar Hardening & Persona Lowering
**Related:** [ADR-0091: Persona EBNF/ANTLR Coupling](./ADR-0091-persona-ebnf-antlr-coupling.md)

---

## Context

Batch K is the first tranche permitted to modify persona grammar. The current grammar
splits personas into two top-level declaration forms — `persona > cognition X@1.0` and
`persona > config X@1.0` — which lower into a single `PersonaIR` whose `cognition` and
`config` fields are `dict[str, ValueIR]`. There are no separate `PersonaCognitionIR` /
`PersonaConfigIR` classes.

Batch K must unify execution personas and cognition personas under a single grammar and
IR model, and add native support for inheritance, visibility, imports, composition,
capability requirements, and overrides — without reimplementing existing IR, runtime,
validation, or determinism logic.

## Decision

Adopt a **unified persona grammar** that lowers into the **existing `PersonaIR`** by
**extending** it with new fields. No new persona IR types are introduced.

### Grammar

```chord
persona > Analyst@1.0 {
    cognition { ... }
    config { ... }
    inheritance { ... }
    visibility { ... }
    imports { persona Shared@1.0 }
    uses { cognition Analyst@1.0 config Analyst@1.0 }
    overrides { ... }
    capabilities { ... }
}
```

> **`imports` vs `uses` (Addendum 3 + Addendum 4):** `imports` is static/compile-time/
> non-behavioural (metadata visibility only); `uses` is behavioural/runtime-affecting/
> execution-linked. They are semantically distinct and MUST NOT be collapsed or treated as
> synonyms. `uses` is a **compile-time composition directive** — it lowers into
> `PersonaIR.cognition` / `PersonaIR.config` (merged) and, on conflict, records metadata in
> `PersonaIR.overrides`. There is **NO `PersonaIR.uses` field**.
>
> **`scope` and `capability` are NOT reserved tokens (Addendum 5).** They remain
> `IDENTIFIER` tokens globally and are **contextual keywords only within persona
> grammar blocks**. `visibility { scope "public" }` parses `scope` as an
> `IDENTIFIER` (validated at AST/IR level); `capabilities { requires "X" }` drops
> the `capability` keyword. This avoids colliding with existing chord files that
> use `scope`/`capability` as map keys or identifiers.
>
> **name@version references are unquoted (Option A).** In `imports`, `inheritance`,
> `uses`, and `overrides`, references are written unquoted (e.g. `persona Shared@1.0`,
> `extends BasePersona@1.0`, `override BasePersona@1.0 { ... }`). Only
> `capabilities { requires "X" }` and `visibility { scope "public" }` use quoted string
> literals. The grammar is the source of truth; raising emits unquoted references.
>
> **Persona metadata provenance (Addendum 6).** Persona metadata is classified as
> **AUTHORED** (written by the persona author), **DERIVED** (deterministically
> computed — merged cognition/config from `uses`, inherited governance, capability
> propagation, non-sensitive conflict results, bundle synthesis), or **INJECTED**
> (system-added: registry, organizational policy, security posture, environment
> bindings, tenant metadata, capability gating). AUTHORED metadata MUST be raised;
> DERIVED MAY be raised if safe and non-sensitive; INJECTED MUST NOT be raised and is
> excluded from round-trip determinism. Provenance tagging implementation is deferred
> to K.5/K.6. **Representation decided (user ruling P-3, 2026-09-23):** a ValueIR
> provenance tag (`provenance: "authored" | "derived" | "injected"`) is the preferred
> representation; the namespace pattern remains a secondary option if needed. Profile
> precedence when declared in both blocks: config wins (ruling P-1, implemented in
> K.1).
>
> **Consolidated clarifications (Addendum 7).** `identity`/`governance`/
> `compatibility` are extracted exclusively from `config { }` (`profile` from either)
> and raised back into `config { }` gated by provenance; uses-conflicts are recorded
> under the reserved namespace `overrides["_conflicts"]` (composite keys such as
> `Base@1.0:governance` are prohibited; `_conflicts` is never raised); raising emits
> the **fully resolved persona** — merged cognition/config — with NO `uses`
> reconstruction (supersedes Addendum 4 §3); uses merge is TRANSITIVE and ORDERED
> (declaration order); deprecation diagnostics for old persona syntax ship in K.1 at
> parser/IR level; runtime hydration changes are K.4-only; `ClusterIR` gains the new
> fields in K.1 while cluster grammar unification is deferred to ECOS.

### IR

```python
class PersonaIR:
    name: str
    version: str
    cognition: dict[str, ValueIR]      # preserved
    config: dict[str, ValueIR]         # preserved
    profile: str | None = None
    profile_refs: list[str] = ...
    identity: dict[str, ValueIR] = ...
    governance: dict[str, ValueIR] = ...
    compatibility: dict[str, ValueIR] = ...
    # NEW (Batch K)
    inheritance: dict[str, ValueIR] = field(default_factory=dict)
    visibility: dict[str, ValueIR] = field(default_factory=dict)
    imports: dict[str, ValueIR] = field(default_factory=dict)   # static, metadata visibility only
    overrides: dict[str, ValueIR] = field(default_factory=dict) # + uses conflicts via reserved "_conflicts" key (never raised)
    capabilities: dict[str, ValueIR] = field(default_factory=dict)
    # NOTE: NO `uses` field. `uses` is a compile-time composition directive that lowers
    # into cognition/config (merged) and overrides (conflict metadata). Raising emits
    # the fully resolved persona; `uses` is NOT reconstructed (Addendum 7 §4).
    # K.2: the seven canonical surfaces (cognition, config, overrides, imports,
    # inheritance, visibility, capabilities) are SCHEMA-LOCKED by
    # tests/unit/test_persona_effective_envelope.py.
```

### EffectiveIR Persona Envelope (K.2)

`PersonaEffectiveIR` mirrors the canonical `PersonaIR` surfaces in resolved form via
seven envelope fields — `persona_cognition`, `persona_config`, `persona_overrides`,
`persona_imports`, `persona_inheritance`, `persona_visibility`, `persona_capabilities`
— populated by `build_effective_persona` as deep copies:

- EffectiveIR receives fully resolved cognition/config; it does NOT receive `uses` blocks.
- `persona_overrides` excludes the internal `"_conflicts"` namespace (never raised, never hydrated).
- Injected metadata (Addendum 6) never enters the `persona_*` mirrors; registry/org/security
  posture metadata reach EffectiveIR only via the resolved `governance_envelope`.
- `profile_refs` are not mirrored — `governance_envelope.profiles` carries the resolved refs.
- The legacy H.2 inheritance path constructs `PersonaEffectiveIR` without the new fields;
  they default to empty dicts (additive-safe).
- Runtime envelope hydration is deferred to K.4 — K.2 delivers EffectiveIR schema fields only.

### Provenance Schema Integration (K.2 documentation note)

When provenance tagging lands in K.5/K.6, it attaches at the `ValueIR` level
(`provenance: "authored" | "derived" | "injected"`, user ruling P-3). The tag propagates
automatically into `PersonaIR` dicts and the `PersonaEffectiveIR.persona_*` mirrors via
deep copy — no further schema change is required. Lowering tags values at extraction
time; raising filters on the tag; round-trip determinism is evaluated over
AUTHORED + safe DERIVED values only.

### Old Syntax

`persona > cognition X@1.0 { }` and `persona > config X@1.0 { }` remain functional and
are marked **deprecated**. They lower into the same `PersonaIR`. Round-tripping raises
**unified** syntax.

## Consequences

- **Positive:** Surgical migration; no parallel IR types; runtime consumes `PersonaIR`
  exclusively; backward compatible (old syntax still parses/lowers); aligns with the
  existing `ClusterIR` shape.
- **Negative:** Requires updating lowering/raising to recognize both old and unified
  forms; requires deprecation warnings; requires migrating tests to assert on `PersonaIR`.
- **Risk:** Grammar change gate — each change to `spec/chord.ebnf` / `Chord.g4` requires
  user sign-off.

## Alternatives Considered

1. **Introduce `PersonaCognitionIR` / `PersonaConfigIR` and wrap them.** Rejected: these
   classes do not exist; introducing them would be a larger refactor and contradict the
   surgical-migration mandate.
2. **Keep split grammar, add blocks elsewhere.** Rejected: does not achieve grammar
   unification.

## References

- `chord/ir/types.py` (`PersonaIR`, `ClusterIR`)
- `chord/grammar/Chord.g4`
- `spec/chord.ebnf`
- `docs/spec/chord/chord-ebnf-frozen.md`
- `docs/design/persona/Batch-K-Persona-Grammar-Hardening-Spec.md`
