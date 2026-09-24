# HITL-3 Batch K: Persona Grammar Hardening & Persona Lowering — Session Log

**Session:** `HITL-3-BATCH-K-PERSONA-GRAMMAR-HARDENING-PERSONA-LOWERING`
**Date of opening:** 2026-09-22
**Mode:** HITL-3 (Governance + Language + IR)
**Status:** 🟡 OPEN — PHASE K.1 IN PROGRESS (Unified Grammar Implementation)

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | Batch K |
| Persona | Governance Architect |
| Mode | HITL-3 (Governance + Language + IR) |
| Purpose | Persona Grammar Hardening, Persona Lowering, PersonaIR Integration |
| Anchor | DECOR-X.8.5 (Governance Provenance Model) |
| Lineage | Successor to Batch J (Governance Compliance & Drift Audit) |
| Predecessor batch | J (Governance Contract Compliance & Drift Audit) — **complete and stable** |
| Successor batches | L (Distributed Runtime) |

### Batch K Firsts

- **Batch K is the first tranche permitted to modify persona grammar.**
- Persona grammar changes must be **deterministic**, **reversible**, and **fully
  integrated** with raising/lowering, IR, EffectiveIR, runtime hydration, governance
  envelopes, replay contracts, and drift detection.
- Persona grammar must **unify execution personas and cognition personas** under a
  single grammar and IR model.

---

## 2. Governance & Documentation Requirements

GC MUST:

- Create the Batch K session log in:

      conversation_history/HITL-3/Batch-K/

- Create all design documents in:

      docs/design/<theme>/

  where `<theme>` includes:
  `persona`, `runtime`, `architecture`, `grammar`, `capabilities`, `registry`.

- Document all architectural decisions in ADRs:

      docs/adr/ADR-K-*.md

- Use governance contracts from:

      project-root/governance/concurrency/

  including:
  - `concurrency-determinism-contract.md`
  - `concurrency-determinism-model.md`
  - `concurrency-ir-extension-implementation-report.md`
  - `concurrency-ir-grammar-extension-design.md`
  - `concurrency-ir-grammar-surface-inventory.md`

- Reference additional governance contracts from:

      docs/governance/

  including evaluator, registry, federation, capability, lifecycle, metadata, drift,
  replay, canonicalization, and governance envelope specifications.

### Clarification & Conflict-Surfacing Obligation

GC MUST ask **any** clarifying question required before beginning any phase.
GC MUST **NOT** proceed with a phase if any ambiguity exists.

Any conflict between contracts and specs with these new requirements MUST be surfaced
with relevant evidence to the user so that clarifications can be made. Whilst contracts
and specs are valuable for context and alignment, it is known that the language and the
implementation may have evolved since some of these contracts were defined or last updated.

---

## 3. Batch K Scope Declaration

Batch K covers the following governance and language domains:

- Persona Grammar Unification
- Persona Inheritance (native grammar support)
- Persona Visibility (public/private)
- Persona Imports (`import persona X@1.0`)
- Persona Composition (`uses cognition`, `uses config`)
- Persona Capability Requirements (`requires capability "X"`)
- Persona Override Semantics (`override { ... }`)
- Persona Conflict Detection (grammar + IR + runtime)
- PersonaIR Schema Definition
- PersonaIR Lowering Pipeline
- PersonaIR Raising Pipeline
- EffectiveIR Integration (persona envelope)
- Runtime Hydration Integration (Batch I compatibility)
- Concurrency Runtime Integration (Batch J.4 compatibility)
- Cognition Runtime Integration (Batch J.5 compatibility)
- Governance Envelope Integration (persona governance metadata)
- Replay Contract Integration (persona determinism)
- Drift Detection Integration (persona drift categories)

### Out of Scope (MUST NOT)

Batch K MUST **NOT** modify:
- scena grammar,
- assembly grammar,
- concurrency grammar.

Batch K MUST **NOT** modify:
- runtime determinism semantics,
- replay contract behavior.

---

## 4. Batch K Phase Structure

Batch K consists of **six phases**:

| Phase | Title | Focus | Primary Output |
|---|---|---|---|
| **K.0** | Persona Grammar Surface Inventory | Inventory all persona grammar surfaces; identify gaps | Surface inventory + gap map |
| **K.1** | Persona Grammar Hardening Specification | Define unified persona grammar (inheritance, visibility, imports, overrides) | Grammar hardening spec |
| **K.2** | PersonaIR Schema Definition & IR Integration | Define PersonaIR; integrate with EffectiveIR | PersonaIR schema + IR integration |
| **K.3** | Lowering & Raising Pipeline Integration | Update lowering/raising to support new persona grammar | Lowering + raising pipeline |
| **K.4** | Runtime Hydration & Governance Envelope Integration | Integrate persona metadata with runtime hydration, envelopes, determinism, replay | Runtime + envelope integration |
| **K.5** | Validation, Drift Detection, Documentation & Examples | Produce validation, drift detection, documentation, examples, ADRs | Validation + docs + ADRs |

### Phase Semantics

- **K.0** inventories all persona grammar surfaces and identifies gaps.
- **K.1** defines the unified persona grammar (inheritance, visibility, imports, overrides).
- **K.2** defines PersonaIR and integrates it with EffectiveIR.
- **K.3** updates lowering/raising to support new persona grammar.
- **K.4** integrates persona metadata with runtime hydration, envelopes, determinism, replay.
- **K.5** produces validation, drift detection, documentation, examples, and ADRs.

---

## 5. Methodology Declaration

Batch K uses the following methodology:

- Grammar-first specification (K.1)
- IR-first schema definition (K.2)
- Deterministic lowering (K.3)
- Deterministic raising (K.3)
- Runtime-first integration (K.4)
- Governance-first validation (K.5)
- Replay-first determinism (K.5)
- Drift-first compliance (K.5)

### Methodology Invariants

- Persona grammar must be **fully round-tripable**.
- PersonaIR must **preserve all persona metadata**.
- Persona inheritance must be **deterministic and conflict-resolved**.
- Persona visibility must be **enforced at lowering and runtime**.
- Persona imports must be **resolved deterministically**.
- Persona capabilities must **integrate with the ECOS capability model**.
- Persona overrides must be **validated and conflict-resolved**.

---

## 6. GC/Zed Clarification Clause

GC and Zed are **REQUIRED** to ask any questions or clarifications needed during **any**
phase of Batch K.

GC MUST **NOT** proceed with a phase if any ambiguity exists.

GC MUST request clarification from the user when:

- grammar semantics are unclear,
- IR schema boundaries are unclear,
- runtime integration rules are unclear,
- governance envelope semantics are unclear,
- capability model semantics are unclear,
- inheritance conflict rules are unclear,
- override semantics are unclear,
- visibility semantics are unclear.

User MUST provide clarifications as needed.

---

## 7. Batch K Opening Summary

Batch K is now open.

- The persona grammar hardening tranche is initialized.
- The DECOR anchor is established.
- The tranche lineage is established.
- The phase structure is defined.
- The governance and documentation requirements are declared.
- The clarification clause is active.

**Proceed to:** Phase K.0 — Persona Grammar Surface Inventory

---

## 8. Clarification Addenda (Binding)

### 8.1 Addendum 1 — Surgical Persona Grammar Unification (2026-09-22)

Binding constraints for all Batch K work involving persona grammar, persona IR, persona
runtime hydration, and persona raising/lowering. Supersedes any prior assumptions.

1. **Surgical Migration, Not Reimplementation** — GC MUST NOT recreate or duplicate
   persona IR types, runtime logic, validation logic, or determinism logic. Migrate
   existing persona IR into a unified `PersonaIR` via composition. Preserve all existing
   persona cognition/config IR classes and wrap them into `PersonaIR`. No parallel
   "new persona" IR types. No tests pointing at old IR while runtime uses new IR.
   Runtime hydration consumes `PersonaIR` exclusively.
2. **Old Persona Syntax MUST Be Lifted, Not Replaced** — `persona > cognition X@1.0`
   and `persona > config X@1.0` MUST remain functional. Identify old syntax, lower into
   cognition/config IR, wrap into `PersonaIR`, mark deprecated, raise unified syntax on
   round-trip. MUST NOT delete/break old syntax or create a separate execution path.
3. **Unified Persona Grammar MUST Use Composition** — `persona > Analyst@1.0 { cognition
   { } config { } }` MUST lower into the same cognition/config IR classes as old syntax.
   MUST NOT reimplement cognition/config IR or create new IR classes for those sections.
4. **Runtime MUST Use PersonaIR Exclusively** — update runtime hydration to consume
   `PersonaIR`. Attach governance envelopes, determinism, replay, drift, capability, and
   override metadata to `PersonaIR`. Persona invocation in scena uses
   `PersonaRuntimeContext` derived from `PersonaIR`.
5. **Tests MUST Be Migrated, Not Rewritten** — migrate persona tests to assert on
   `PersonaIR`; preserve cognition/config tests; round-trip tests use unified syntax;
   old-syntax tests continue to pass.
6. **Clusters MUST Follow the Same Migration Strategy** — apply the same unification to
   clusters in ECOS: identify old syntax, wrap cognition/config IR into `ClusterIR`,
   deprecate old syntax, introduce unified grammar, migrate runtime and tests. MUST NOT
   recreate cluster IR or runtime logic.
7. **Documentation Requirements** — record clarifications in this session log,
   `docs/design/persona/Batch-K-Persona-Grammar-Hardening-Spec.md`, and ADRs
   `ADR-XXX-unified-persona-grammar.md` and `ADR-XXX-persona-ebnf-antlr-coupling.md`.
   Reference `governance/concurrency/*`, `docs/governance/*`, existing persona IR
   definitions, and existing persona runtime hydration paths.
8. **Clarification Clause** — ask the user whenever grammar semantics, IR boundaries,
   runtime integration rules, governance envelope semantics,
   inheritance/visibility/import/override semantics, or capability model semantics are
   unclear. MUST NOT proceed with any Batch K phase if ambiguity exists.

**Grammar change gate:** dependent upon the level of changes required. Since X.M.1 the
language has had to evolve toward Release Candidate. Changes to grammar must always be
approved based on either the tranche preamble indicating it or through challenging the
change and asking for clarification.

### 8.2 Addendum 2 — IR Reality Alignment (2026-09-22)

Authoritative corrections superseding prior assumptions.

1. **`PersonaCognitionIR` / `PersonaConfigIR` DO NOT EXIST** — the current codebase
   defines `PersonaIR` with `cognition: dict[str, ValueIR]` and `config: dict[str,
   ValueIR]`. There are NO separate IR classes for cognition or config. GC MUST NOT
   attempt to preserve or wrap `PersonaCognitionIR`/`PersonaConfigIR`. Treat the existing
   `PersonaIR` as the canonical unified IR.
2. **Unification MUST Extend `PersonaIR`, NOT Introduce New IR Types** — MUST NOT
   introduce `PersonaCognitionIR`/`PersonaConfigIR`. Extend the existing `PersonaIR`
   with new fields: `inheritance`, `visibility`, `imports`, `overrides`, `capabilities`.
   Preserve `cognition`/`config` as `dict[str, ValueIR]`. No parallel persona IR types.
3. **Unified Persona Grammar MUST Lower Into Existing `PersonaIR`** —
   `persona > Analyst@1.0 { cognition { } config { } inheritance { } visibility { }
   imports { } overrides { } capabilities { } }` MUST lower into the existing `PersonaIR`
   with the new fields as `dict[str, ValueIR]`. No new IR classes for cognition/config.
4. **Old Syntax MUST Be Lifted Into Existing `PersonaIR`** — old `persona > cognition`
   / `persona > config` forms lower into `PersonaIR(name, version, cognition=<dict>,
   config=<dict>)`. Mark deprecated but keep functional. Raise unified syntax on
   round-trip.
5. **Runtime MUST Consume `PersonaIR` Exclusively** — runtime hydration uses `PersonaIR`
   as the single persona IR type. Attach governance envelopes, determinism, replay,
   drift, capability, and override metadata to `PersonaIR`.
6. **Tests MUST Be Migrated to `PersonaIR`** — migrate persona tests to assert on
   `PersonaIR`; preserve cognition/config tests; round-trip tests use unified syntax;
   old-syntax tests continue to pass.
7. **`ClusterIR` MUST Follow the Same Strategy** — `ClusterIR` already mirrors `PersonaIR`
   (`cognition`/`config` as `dict[str, ValueIR]`). Unify cluster grammar in ECOS using
   the same strategy: extend `ClusterIR` with new fields, preserve cognition/config
   dicts, deprecate old syntax, introduce unified grammar, migrate runtime and tests.
   No new cluster IR types.
8. **Grammar Change Gate Confirmation** — Batch K is explicitly authorized to modify
   persona grammar. GC MUST surface each grammar change for user sign-off before
   modifying `spec/chord.ebnf` and `Chord.g4`.

### 8.3 Addendum 3 — Imports vs Uses Distinction (2026-09-22)

Binding for all Batch K grammar, IR, lowering, raising, runtime hydration, and ECOS
cluster unification work.

1. **`imports` and `uses` are semantically distinct.**
   - **`imports`** is **static**, **compile-time**, and **non-behavioural**. It provides
     metadata visibility only. It allows inheritance, overrides, capability resolution,
     governance envelope propagation, and conflict detection. It does NOT attach cognition
     behaviour, config behaviour, IO schema, hooks, epistemic operations, memory model, or
     consensus behaviour. Approved syntax: `imports { persona "Shared@1.0" persona
     "Reviewer@2.0" }`.
   - **`uses`** is **behavioural**, **runtime-affecting**, and **execution-linked**. It
     attaches persona behaviour to the caller: reasoning modality, epistemic operations,
     hooks, memory model, consensus behaviour, IO schema, and metadata requirements.
     Approved syntax: `uses cognition "Analyst@1.0"` and `uses config "Analyst@1.0"`.
   - GC MUST NOT collapse these constructs, treat them as synonyms, or remove either.
2. **Grammar surface** — unified persona grammar includes BOTH: `imports { persona "X@Y" }`,
   `uses cognition "X@Y"`, `uses config "X@Y"`. Lowering maps `imports →
   PersonaIR.imports` and `uses → PersonaIR.overrides / PersonaIR.cognition /
   PersonaIR.config` (depending on block). Raising preserves the distinction.
3. **IR requirements** — no new IR types for imports or uses. Extend `PersonaIR` with
   `imports: dict[str, ValueIR]` and `uses: dict[str, ValueIR]` (NEW, if needed for
   clarity). Runtime hydration interprets `imports` as metadata visibility only and `uses`
   as behavioural composition.
4. **Runtime requirements** — `imports` affect inheritance, override resolution,
   capability resolution, governance envelope propagation, and conflict detection. `uses`
   affect persona runtime behaviour, epistemic operations, hooks, memory, IO schema,
   metadata requirements, and consensus behaviour. Runtime determinism and replay metadata
   reflect both constructs distinctly.
5. **Documentation** — create `docs/user/chord/persona-imports-vs-uses.md` (end-user
   focused) explaining what imports does, what uses does, why they differ, when to use
   each, examples, lowering/raising behaviour, and runtime behaviour.

### 8.4 Addendum 4 — Removal of `PersonaIR.uses` & Correct Lowering Semantics (2026-09-22)

Supersedes any prior assumption regarding the IR shape for `uses`.

> **Amended by Addendum 7 (2026-09-23):** item 2's "record conflict metadata in
> `PersonaIR.overrides`" is refined to the reserved namespace `overrides["_conflicts"]`
> (never raised), and item 3 (reconstruct `uses { ... }` when raising) is **superseded**
> — raising emits the fully resolved persona with NO `uses` reconstruction. See §8.7.

1. **Removal of `PersonaIR.uses`** — REMOVE the `uses: dict[str, ValueIR]` field from the
   `PersonaIR` schema. MUST NOT introduce any new IR field dedicated to `uses`. MUST NOT
   create parallel IR paths for behavioural composition. Preserve the existing `PersonaIR`
   shape: `cognition`, `config`, `overrides` (plus Batch K extensions: `inheritance`,
   `visibility`, `imports`, `capabilities`).
2. **Correct lowering semantics for `uses`** — `uses cognition "X@Y"` lowers into
   `PersonaIR.cognition` by merging the cognition dict of persona X@Y; `uses config "X@Y"`
   lowers into `PersonaIR.config` by merging the config dict of persona X@Y; if both are
   present, both are merged; on conflict, apply persona override semantics and record
   conflict metadata in `PersonaIR.overrides`. Treat `uses` as a **compile-time behavioural
   composition directive**, NOT as metadata. MUST NOT store `uses` as a separate IR field.
3. **Correct raising semantics for `uses`** — reconstruct unified persona syntax using
   `uses { cognition "X@Y" config "X@Y" }` based on metadata inferred from merged
   cognition/config fields. MUST NOT raise a `uses` dict.
4. **Runtime hydration requirements** — runtime hydration sees the merged
   cognition/config fields; it does NOT see a separate `uses` field; `uses` affects persona
   runtime behaviour only through merged fields; determinism, replay, and drift detection
   operate on merged fields. Treat `uses` as a **compile-time composition directive**, NOT
   as runtime metadata.
5. **Documentation** — update `Batch-K-Persona-Grammar-Hardening-Spec.md`, `ADR-0090`,
   `ADR-0091`, and `persona-imports-vs-uses.md` to reflect: `uses` is behavioural
   composition; `imports` is metadata visibility; `uses` lowers into
   cognition/config/overrides only; no `PersonaIR.uses` field exists.

### 8.5 Addendum 5 — Reserved Keyword Conflict Resolution: `scope` / `capability` (2026-09-23)

Resolves a conflict surfaced during K.1 grammar application: the initially proposed
`SCOPE` and `CAPABILITY` lexer tokens collided with existing chord files that use
`scope` and `capability` as map keys / identifiers (e.g. `scope: "session"` in a
`memory` block, `capability: "sm90"` in a resources block).

1. **`scope` and `capability` are NOT reserved tokens.** They remain `IDENTIFIER`
   tokens globally. The `SCOPE` and `CAPABILITY` lexer token definitions are rolled
   back.
2. **Contextual parsing only within persona grammar blocks:**
   - `visibility { scope "public" }` — `scope` is parsed as an `IDENTIFIER` and
     validated at AST/IR level.
   - `capabilities { requires "risk-analysis" }` — the `capability` keyword is
     dropped entirely; `requires` is the existing `REQUIRES` token.
3. **No existing chord fixtures or resource grammar are modified.**
4. **Documentation updated:** `Batch-K-Persona-Grammar-Hardening-Spec.md`, `ADR-0090`,
   `ADR-0091`, and `persona-imports-vs-uses.md` record that `scope`/`capability` remain
   identifiers and are contextual keywords only within persona grammar blocks.
5. **Regenerated** the grammar draft with contextual rules and re-ran `chord-sanity`
   (70/70 files pass).

### 8.6 Addendum 6 — Persona Metadata Provenance Model (2026-09-23)

> **Renumbering note:** user-supplied as "Addendum 5"; recorded as **Addendum 6** to
> avoid collision with the already-recorded Addendum 5 (§8.5, `scope`/`capability`).
> Renumbering authorized by the user. All internal references to the provenance
> addendum resolve to **Addendum 6**.

**Ticket:** `BATCH-K-K1-PROV-01` — Persona Metadata Provenance Model
**Status:** 📋 RECORDED — documentation created now; implementation DEFERRED to K.5/K.6
**Authority:** Binding — authoritative for the Batch K design lineage

1. **Provenance classes.** Persona metadata MUST be classified into three provenance
   categories:
   - **AUTHORED** — explicitly written by the persona author inside the persona file
     (authored identity, governance, compatibility, profile, cognition, config fields).
   - **DERIVED** — computed deterministically from authored metadata, persona
     composition, inheritance, overrides, capability resolution, or persona bundles.
     NOT authored and NOT injected; safe, deterministic; MAY be raised if appropriate.
     Examples: merged cognition/config from `uses { }`; inherited governance from base
     personas; capability propagation; non-sensitive conflict-resolution results;
     persona bundle synthesis.
   - **INJECTED** — added by the system from registry, organizational policy, security
     posture, environment bindings, or capability gating. MUST NOT be raised and MUST
     NOT participate in round-trip determinism. Examples: org-level governance
     overlays; security posture metadata; registry-internal identifiers; environment
     bindings; tenant metadata; capability gating rules.
2. **Round-trip rules (binding).**
   - AUTHORED metadata MUST be raised.
   - DERIVED metadata MAY be raised if safe and non-sensitive.
   - INJECTED metadata MUST NOT be raised.
   - Round-trip determinism is defined over AUTHORED + safe DERIVED metadata only;
     INJECTED metadata is excluded from round-trip analysis entirely.
3. **IR representation (documented, NOT implemented).** Two candidate models are
   recorded for K.5/K.6:
   - **Option P-1 (provenance tag):** `ValueIR` gains
     `provenance: "authored" | "derived" | "injected"`.
   - **Option P-2 (namespace):** metadata blocks are partitioned as
     `authored: { ... }`, `derived: { ... }`, `_system: { ... }` (injected, never
     raised).
   GC provisional recommendation: **Option P-1** (additive, grammar-neutral, preserves
   the authored surface). Final choice is deferred to K.5/K.6 and requires user
   confirmation.
4. **Raising/lowering implications (binding when implemented).** Lowering MUST tag
   metadata with provenance; raising MUST emit AUTHORED + safe DERIVED metadata only;
   raising MUST NOT emit INJECTED metadata; round-trip MUST ignore INJECTED metadata
   entirely.
5. **Documentation created now:** `Batch-K-Persona-Grammar-Hardening-Spec.md` (§10),
   `ADR-0090`, `ADR-0091`, `docs/user/chord/persona-imports-vs-uses.md`.
6. **Scheduling:** implementation of provenance tagging and selective raising is
   deferred to the end of Batch K (K.5/K.6). Only documentation and this ticket were
   required now.

### 8.7 Addendum 7 — Consolidated Clarification Directive (Points 1–8) (2026-09-23)

> **Renumbering note:** user-supplied as "Addendum 6"; recorded as **Addendum 7**
> (see §8.6 renumbering note). These clarifications are authoritative for Batch K
> persona grammar hardening, lowering, raising, and IR semantics, and supersede any
> prior assumptions.

1. **Field extraction source.** `identity`, `governance`, and `compatibility` are
   extracted EXCLUSIVELY from the `config { }` block in unified persona syntax. These
   fields MUST NOT be extracted from `cognition { }`. `profile` MAY be extracted from
   either block.
2. **Raising of identity/governance/compatibility.** These fields are raised back into
   the `config { }` block during round-trip, gated by the provenance model (Addendum
   6): AUTHORED values MUST be raised; DERIVED values MAY be raised if safe; INJECTED
   values MUST NOT be raised. Registry/org/security posture metadata MUST NOT be
   surfaced.
3. **Uses-conflict recording.** Uses-conflicts MUST NOT be recorded using composite
   keys such as `Base@1.0:governance`. Conflicts are recorded under a reserved
   metadata namespace: `overrides["_conflicts"] = { ... }`. Raising MUST NOT emit
   `_conflicts`.
4. **Uses raising semantics.** GC MUST NOT attempt to reconstruct a `uses { }` block
   during raising. GC MUST emit the fully resolved persona: `cognition` = merged
   cognition, `config` = merged config. Literal reconstruction of `uses { }` is NOT
   required and MUST NOT be attempted without provenance. **This supersedes Addendum
   4 §3 and log §9.3.**
5. **Uses merge semantics.** TRANSITIVE (A uses B and B uses C → A receives
   merged(B, C)) and ORDERED (merge order follows declaration order). Deterministic.
6. **Deprecation warnings.** GC MUST emit deprecation diagnostics in K.1, at
   parser/IR level, for `persona > cognition X@Y` and `persona > config X@Y`.
7. **Runtime hydration scope.** NO runtime hydration changes in K.1; hydration changes
   belong to Phase K.4.
8. **ClusterIR unification scope.** `ClusterIR` is extended with the new Batch K
   fields in K.1; cluster grammar unification is deferred to ECOS (Addendum 2 §7).

#### Resolution of GC blockers — 8/8 ANSWERED

| # | GC blocker (question raised at K.1 halt) | Ruling |
|---|---|---|
| 1 | Extraction source for identity/governance/compatibility | `config { }` only (`profile`: either) |
| 2 | Raiser drops extracted metadata (round-trip lossy) | raised into `config { }`, provenance-gated (Addendum 6) |
| 3 | Uses-conflict composite keys break grammar (`Base@1.0:governance`) | reserved `_conflicts` namespace; never raised |
| 4 | Addendum 4 §3 vs Addendum 4 §2 contradiction (uses raising without provenance) | resolved — emit fully resolved persona; no uses reconstruction |
| 5 | Uses merge transitivity undefined | transitive + declaration-order, deterministic |
| 6 | Deprecation warnings now or K.5 | K.1, parser/IR level |
| 7 | Runtime hydration scope K.1 vs K.4 | K.4 only |
| 8 | Cluster unification scope | `ClusterIR` fields in K.1; grammar unification in ECOS |

#### Residual items (RESOLVED — user rulings confirmed 2026-09-23)

- **P-1 `profile` precedence — CONFIRMED: config wins.** When `profile` is declared in
  BOTH `cognition { }` and `config { }`, config wins (config is the operational
  surface); deterministic. Implemented in K.1: cognition's profile is popped only when
  config lacks one (cognition retains its entry otherwise).
- **P-2 `_conflicts` record schema — CONFIRMED as proposed.** Internal-only (never
  raised). Per-conflict records `{ key, source_ref, candidates, resolved, origin:
  "uses-merge" }` encoded as `ValueIR` map values under `overrides["_conflicts"]`.
  Implemented in K.1 exactly; covered by unit tests.
- **P-3 provenance representation — CONFIRMED: ValueIR provenance tag preferred.**
  Namespace representation remains available as a secondary pattern if needed.
  Implementation still deferred to K.5/K.6. See spec §10.3.

---

## 9. Phase K.1 — Unified Grammar Implementation

**Phase:** K.1 — Persona Grammar Hardening Specification
**Status:** 🟢 COMPLETE — implementation applied, tested, and recorded (2026-09-23)
**Date opened:** 2026-09-22

### 9.1 Approved Grammar Forms (Confirmed)

The following unified persona grammar constructs are **APPROVED** and MUST be implemented
in K.1:

**`imports` block — metadata visibility (compile-time):**

```chord
imports {
    persona Shared@1.0
}
```

> **Corrected (2026-09-23):** earlier versions of these examples used quoted
> references (`persona "X@Y"`), which contradict the Option A decision (§9.6) and fail
> to parse. The grammar uses unquoted `nameWithVersion`; examples above are the
> parseable form.

- metadata visibility only
- enables inheritance, overrides, capability resolution, conflict detection
- does NOT attach runtime behaviour
- lowers into `PersonaIR.imports` (`dict[str, ValueIR]`)

**`uses` block — behavioural composition (compile-time → runtime):**

```chord
uses {
    cognition Analyst@1.0
    config Analyst@1.0
}
```

- behavioural composition
- attaches cognition/config behaviour of referenced persona
- lowers into `PersonaIR.cognition` / `PersonaIR.config` via MERGE
- MUST NOT create `PersonaIR.uses`
- MUST NOT store `uses` as metadata
- MUST NOT create parallel IR paths

### 9.2 Confirmed Lowering Semantics

- `imports` → `PersonaIR.imports`
- `uses cognition` → merge referenced persona's cognition dict into `PersonaIR.cognition`
- `uses config` → merge referenced persona's config dict into `PersonaIR.config`
- conflicts → resolved via persona override semantics → `PersonaIR.overrides`
- MUST NOT introduce `PersonaIR.uses`

### 9.3 Confirmed Raising Semantics

- Raise unified persona syntax using `uses { cognition "X@Y" config "X@Y" }` based on
  metadata inferred from merged cognition/config fields.
- MUST NOT raise a `uses` dict.

> **SUPERSEDED (Addendum 7 §4, 2026-09-23):** `uses` is **NOT reconstructed** during
> raising. The fully resolved persona (merged cognition/config) is emitted. Conflict
> recording is refined by Addendum 7 §3 (reserved `_conflicts` namespace, never
> raised). See §8.7.

### 9.4 Confirmed Runtime Semantics

- runtime hydration sees merged cognition/config fields
- runtime hydration does NOT see a separate `uses` field
- `imports` affect metadata visibility only
- `uses` affect persona runtime behaviour via merged fields
- determinism, replay, drift detection operate on merged fields

### 9.5 K.1 Implementation Scope

- update the unified persona grammar in the design spec
- prepare the EBNF/ANTLR4 change proposals (DO NOT modify grammar files yet)
- update lowering/raising logic in the design spec
- update runtime hydration design notes
- update ADR-0090 and ADR-0091 with final grammar forms
- update end-user documentation in `docs/user/chord/persona-imports-vs-uses.md`

**Grammar gate:** MUST NOT modify `spec/chord.ebnf` or `Chord.g4` until explicit sign-off
is given for each grammar change.

### 9.6 Grammar vs Syntax Conflict Resolution — Quoted vs Unquoted (Option A, 2026-09-23)

A conflict was surfaced between the **approved syntax** (quoted name@version references,
per the K.1 opening prompt and addenda) and the **applied, signed-off grammar** (unquoted
`nameWithVersion`). The grammar uses unquoted references:

```antlr
personaImportsBody       : LBRACE (PERSONA nameWithVersion)* RBRACE ;
personaUsesBody          : LBRACE (COGNITION nameWithVersion | CONFIG nameWithVersion)* RBRACE ;
personaInheritanceBody   : LBRACE (EXTENDS nameWithVersion)* RBRACE ;
personaOverridesBody     : LBRACE (OVERRIDE nameWithVersion mapValue)* RBRACE ;
```

A synthetic test confirmed quoted references fail to parse (`mismatched input near
'"BasePersona@1.0"' expected '>', IDENTIFIER`). The raising code was emitting quoted
strings, which would break round-trip determinism.

**Decision (user directive):** Adopt **Option A** — the grammar is the source of truth.

1. Unified persona grammar continues to use **unquoted** `nameWithVersion` references:
   `persona Shared@1.0`, `extends BasePersona@1.0`, `override BasePersona@1.0 { ... }`.
2. `raising.py` updated to emit **unquoted** references.
3. Docs updated to unquoted syntax: `Batch-K-Persona-Grammar-Hardening-Spec.md`,
   `ADR-0090`, `ADR-0091`, `persona-imports-vs-uses.md`.
4. `spec/chord.ebnf` and `Chord.g4` are **NOT modified**; the grammar gate is NOT reopened.
5. `chord-sanity` re-run to confirm round-trip determinism.

Only `capabilities { requires "X" }` and `visibility { scope "public" }` use quoted
string literals (their grammar rules use `STRING_LITERAL`).

### 9.7 K.1 Implementation Completion Record (2026-09-23)

**Status:** 🟢 COMPLETE. All planned K.1 code changes applied and verified. The grammar
file gate remained CLOSED: `spec/chord.ebnf`, `Chord.g4`, and
`scripts/generate_chord_g4_from_spec.py` were not modified and no parser rebuild was
performed.

**Implementation changes — `chord/ir/builder.py`:**

- Unified persona lowering (Addendum 7 §1): `identity`/`governance`/`compatibility`
  extracted EXCLUSIVELY from `config { }`; `profile` and `use profile` extracted
  config-first with cognition fallback (ruling P-1 — cognition's entry is popped only
  when config lacks one).
- Legacy `persona > cognition/config` path preserved unchanged, plus a deterministic
  deprecation diagnostic `BATCHK-DEP-001` (warning, category `persona`) emitted per
  legacy declaration at IR level (Addendum 7 §6).
- `IRBuilder.diagnostics: list[dict[str, str]]` added (entries:
  `{code, severity, category, message}`); reset at the start of every
  `build_file_ir` invocation so diagnostics never leak across files.
- `_resolve_persona_uses` rewritten (Addendum 7 §5): TRANSITIVE (referenced personas
  fully resolved before merging), declaration-ORDERED, deterministic cycle-break
  (in-progress set). On genuine value conflict the caller's explicit declaration wins
  and the conflict is recorded under the reserved namespace
  `overrides["_conflicts"]` as `ListIR[MapIR{key, source_ref, candidates, resolved,
  origin: "uses-merge"}]` (ruling P-2). Only differing values are recorded; equal
  values merge silently; pre-existing `_conflicts` entries are preserved.

**Implementation changes — `chord/ir/raising.py`:**

- Config block (Addendum 7 §2): plain config keys first (sorted), then extracted
  metadata raised back as `identity: { … }` / `governance: { … }` /
  `compatibility: { … }` (deterministic sorted order), then `profile: "x"`, then
  `use profile "ref"` lines. Block emitted when any of the four are non-empty.
- Overrides: `overrides["_conflicts"]` is filtered from raising — the reserved
  namespace is never emitted (Addendum 7 §3).
- Docstring updated to cite Addendum 7 §2/§3/§4; NO `uses` reconstruction is
  performed (the fully resolved persona is emitted).

**Validation results:**

| Check | Command | Result |
|---|---|---|
| New K.1 unit tests | `pytest tests/unit/test_persona_unified_grammar.py tests/unit/test_ir_persona_cluster_builder.py` | **16 passed** (10 new + 6 legacy) |
| Fixture sanity gate | `chord-sanity tests/` | **70/70 passed** |

New test coverage (`tests/unit/test_persona_unified_grammar.py`): unified lowering of
all persona sections; config-only metadata extraction; profile config-wins and
cognition fallback; transitive + ordered uses merge (Leaf→Mid→Top); `_conflicts`
schema and non-raising; fully-resolved raising shape (no `uses` block, metadata inside
`config { }`); `BATCHK-DEP-001` for legacy syntax and clean diagnostics for unified
syntax plus per-file diagnostics reset; round-trip determinism
(parse → IR → raise → parse → IR → raise with `raise₂ == raise₁`).

**Governance/doc sync in this record:** session log §8.7 rulings P-1/P-2/P-3 recorded
as CONFIRMED; spec §5.1 (P-1 confirmed), §10.3 (P-3 decided: ValueIR provenance tag
preferred, namespace secondary, implementation still deferred to K.5/K.6), and §4.1
(grammar-drift correction, see §9.8) updated; ADR-0090 provenance note synced with the
P-3 decision; ADR-0091 unchanged (no further sign-off required — no grammar files
were touched).

### 9.8 Grammar-Drift Findings (recorded for user appraisal)

Per user directive, drift between the hardened grammar and older sources is recorded
for appraisal rather than silently mass-fixed:

1. **Colon-required fields.** The hardened grammar requires COLON for `description`,
   `reasoning_modality`, and `profile` (`descriptionField : DESCRIPTION COLON
   stringValue`, `reasoningModalityField : REASONING_MODALITY COLON STRING_LITERAL`,
   `profileField : PROFILE COLON STRING_LITERAL`). Colon-less forms now hard-fail at
   parse (`missing token … expected ':'`):
   - the K.1 temp verification script (`scripts/_tmp_test_pipeline.py`, since deleted)
     used colon-less forms → parse error; corrected to colon form during verification,
     then superseded by the unit-test suite;
   - the Batch-K spec §4.1 "Approved Syntax" example used colon-less
     `description`/`profile` → corrected in this session with a drift note;
   - a repo sweep for colon-less `description|reasoning_modality|profile "…"` forms
     found no other occurrences in code or fixtures; `chord-sanity tests/` 70/70
     confirms all checked-in fixtures parse under the hardened grammar.
2. **Session log §9.1 quoted references.** §9.1's original examples used quoted
   references (`persona "X@Y"`, `cognition "Analyst@1.0"`), contradicting the Option A
   decision (§9.6: unquoted `nameWithVersion` is the source of truth) and failing to
   parse. Corrected in this session; flagged here for appraisal.
3. **`use profile` duplicate collapse (residual defect, deferred).** The parser emits
   one `{'use_profile': …}` dict per occurrence and `IRBuilder.map_fields` overwrites
   duplicate dict keys — two `use profile` lines in one block silently keep the last
   (lossy lowering for multiple profile refs). `_extract_profile_refs` already accepts
   a `ListIR` shape should the visitor ever group refs. Flagged for K.3
   (lowering/raising pipeline) appraisal; no change made in K.1.

---

## 10. Phase K.2 — PersonaIR Schema Definition & EffectiveIR Envelope Integration

**Status:** 🟢 COMPLETE (2026-09-23). Schema and envelope phase; **no grammar changes**
(gate remained CLOSED), no runtime hydration changes (deferred to K.4), no provenance
implementation (deferred to K.5/K.6), no cluster grammar unification (ECOS scope).

### 10.1 K.2 Mandate (user opening prompt, binding)

- `PersonaIR` MUST contain the seven canonical surfaces — `cognition`, `config`,
  `overrides`, `imports`, `inheritance`, `visibility`, `capabilities` — and MUST NOT
  gain a `uses` field.
- `PersonaEffectiveIR` MUST include `persona_cognition`, `persona_config`,
  `persona_overrides`, `persona_imports`, `persona_inheritance`, `persona_visibility`,
  `persona_capabilities` — resolved cognition/config, no uses blocks, no injected
  metadata; envelope hydration deferred to K.4.
- Provenance model documented only (spec + ADR-0090 + ADR-0091 schema-level notes).
- Round-trip determinism remains defined over authored + safe derived metadata only.

### 10.2 Schema Changes (code)

- `chord/ir/types.py` — `PersonaIR`: schema-contract comment added documenting the
  seven canonical surfaces, the K.1 dedicated fields, the no-`uses` invariant, and the
  `overrides["_conflicts"]` reserved namespace. No field changes required — K.1
  lowering already produces the mandated shape.
- `chord/ir/types.py` — `PersonaEffectiveIR`: seven `persona_*` envelope fields added
  (all `dict[str, ValueIR]`, `default_factory=dict`), placed after
  `compatibility_metadata`, before `governance_envelope`.
- `chord/ir/effective_builder.py` — `build_effective_persona`: the seven fields are
  populated with `copy.deepcopy` from `PersonaIR`; `persona_overrides` excludes
  `"_conflicts"`. Pre-K.2 fields (`fields`, `*_metadata`, `governance_envelope`)
  unchanged.

### 10.3 GC Rulings Applied (CONFIRMED by user, 2026-09-23)

These rulings were made by GC to keep K.2 unblocked; each is conservative and
consistent with the addenda. **All four rulings were CONFIRMED by the user
(2026-09-23) and are binding for K.3 onwards:**

1. **K.2-R1 — PersonaIR retains K.1 dedicated fields.** "identity/governance/
   compatibility stored ONLY under config { }" is interpreted as the authored/raised
   home of that metadata (Addendum 7 §1) — the `config` dict never carries the
   extracted keys (already tested in K.1). The dedicated fields (`identity`,
   `governance`, `compatibility`, `profile`, `profile_refs`) remain the in-IR storage;
   removing them would break K.1 tests and contradict ADR-0090's IR sketch.
2. **K.2-R2 — `persona_overrides` excludes `_conflicts`.** The reserved namespace is
   internal-only (never raised per Addendum 7 §3), so the envelope mirror excludes it
   too. Conflict telemetry, if wanted at runtime, would arrive via a K.4 diagnostics
   channel rather than through the envelope mirror.
3. **K.2-R3 — `profile_refs` not mirrored into the envelope.**
   `governance_envelope.profiles` already carries the RESOLVED profile refs and
   `PersonaEffectiveIR.profile` already exists; mirroring raw refs would duplicate
   resolution state.
4. **K.2-R4 — legacy H.2 inheritance path left default-empty.**
   `chord/ir/inheritance.py` constructs `PersonaEffectiveIR` without the new fields;
   they default to empty dicts. Documented as additive-safe rather than retrofitting
   the legacy path (which ECOS will revisit).

### 10.4 Validation Results

| Check | Command | Result |
|---|---|---|
| K.2 schema-lock + envelope tests | `pytest tests/unit/test_persona_effective_envelope.py tests/unit/test_persona_unified_grammar.py tests/unit/test_ir_persona_cluster_builder.py` | **30 passed** (13 new K.2 + 10 K.1 + 7 legacy) |
| Effective-builder suites | `pytest tests/unit/test_ir_effective_builder.py tests/unit/test_ir_builder.py` | **100 passed** |
| Fixture sanity gate | `chord-sanity tests/` | **70/70 passed** |
| Pre-existing failures | 5 runtime/stdlib test files vs commit `3847a9c` (isolated worktree) | **identical failures at HEAD and working tree** — none introduced by K.2 (see §10.5) |

New test coverage (`tests/unit/test_persona_effective_envelope.py`): `PersonaIR` /
`PersonaEffectiveIR` schema locks (seven canonical surfaces, no `uses`, K.1 dedicated
fields retained, legacy construction additive-safe); envelope population mirrors all
canonical surfaces; resolved-form cognition (uses merged); config free of extracted
metadata keys; `persona_overrides` excludes `_conflicts` while preserving authored
override entries; no `uses` surface anywhere in the envelope; deep-copy isolation in
both directions; pre-K.2 envelope fields still populated.

### 10.5 Pre-Existing Test Failures (recorded for user appraisal)

Per user directive, recorded rather than silently fixed. A broad
`pytest tests/unit -k "persona or cluster or effective or raising or inheritance"`
run surfaces **9 failed + 7 errors** outside Batch K surfaces. Verification via an
isolated git worktree at commit `3847a9c` (last commit, pre-Batch-K working tree)
shows the **same failures exist at HEAD** — they pre-date the entire Batch K working
tree and are NOT K.1/K.2 regressions:

1. **Runtime replay tests** (`test_runtime_errors_v2_b13.py`, `test_runtime_loop_v2_b12.py`,
   `test_runtime_errors_diagnostics.py`): replay error-code assertions
   (`E-REPLAY-VALIDATION-FAILED` vs expected `E-PERSONA-INA…`) and a test-helper
   signature mismatch (`capture_error() takes 1 positional argument but 2 were given`).
   Runtime-side test outdatedness relative to the hardened persona paths.
2. **Stdlib loader tests** (`test_stdlib_loader.py`, `test_stdlib_loader_integration.py`):
   `StdlibLoadError` / `ChordParseError` — checked-in `standard_library/` chord sources
   no longer parse under the hardened grammar (see §9.8 finding 1) or reference files
   the loader cannot resolve.

Suggested disposition (for user decision): schedule a stdlib chord-source migration
(aligned with the ECOS/Batch-K grammar) and a runtime test refresh, likely as a K.5
validation item or a dedicated remediation ticket.

### 10.6 Documentation Updates (this phase)

- Spec (`docs/design/persona/Batch-K-Persona-Grammar-Hardening-Spec.md`): new §5.4
  (PersonaIR schema, schema-locked), new §7.0 (EffectiveIR persona envelope fields),
  §7 pre-existing K.4 planning bullets relabelled §7.0.1, §10.3 K.2 provenance
  integration-plan note. No section renumbering.
- `ADR-0090`: IR section schema-lock note; new "EffectiveIR Persona Envelope (K.2)"
  and "Provenance Schema Integration (K.2 documentation note)" subsections.
- `ADR-0091`: K.2 schema-level provenance note (no schema change needed when tagging
  lands; ValueIR tag propagates via deep copy; raising filters on tag).

---

## 11. Session Log Maintenance

This log will be updated at each phase completion (K.0 → K.1 → ... → K.5) with:

- Decisions made
- Design patterns established
- Risks realized / mitigated
- Test coverage gaps found
- Changes to timeline
- Clarifications requested and received

**Last Updated:** 2026-09-23 (K.5/K.6 COMPLETE — Addendum 6 provenance model
implemented: ValueIR provenance tag (authored/derived/injected, K.5-Q2
in-memory only), lowering tagging of uses-merge/_conflicts/profile/posture
values as DERIVED (K.5-Q1), and provenance-aware enforcement stripping
INJECTED at the three persona exits — build_effective_persona,
raise_persona_to_chord, RuntimeHydrationLayer (K.5-Q3); provenance suite
25/25, targeted regression 245 passed, chord-sanity 76/76; grammar gate
remained CLOSED; full-suite failure taxonomy recorded in §15 — all 165
failure records verified pre-existing vs commit 3847a9c, zero
Batch-K-attributable)

---

## 12. Phase K.3 — Lowering & Raising Pipeline Integration

### 12.1 K.3 Mandate (user opening prompt, binding)

- **Lowering:** config-only extraction of `identity`/`governance`/`compatibility`
  (Addendum 7 §1); P-1 profile precedence (config wins, cognition fallback);
  transitive + declaration-ordered deterministic uses merge (Addendum 7 §5);
  conflicts recorded under `overrides["_conflicts"]` only, no composite keys
  (Addendum 7 §3); resolved-form persona — no `uses` block in IR (Addendum 7 §4);
  provenance documented only (implementation deferred to K.5/K.6, Addendum 6).
- **Raising:** resolved-form (no uses reconstruction); provenance-gated metadata
  raising (injected never raised); profile raised into `config { }`;
  `overrides["_conflicts"]` excluded; `raise₂ == raise₁` over authored + safe
  derived metadata.
- **§9.8 drift item:** deterministic collapse of repeated `use profile` entries —
  preserve order of appearance, remove duplicates, stable list semantics.
- **Scope:** NO grammar changes (gate closed), NO runtime hydration (K.4), NO
  provenance implementation (K.5/K.6), NO cluster grammar unification (ECOS).

### 12.2 Code Changes

1. **`chord/ir/builder.py` — `map_fields` list branch (defect fix).** Persona and
   cluster bodies lower through a list of single-key dicts; the previous
   implementation assigned `out[key] = convert_value(value)` per occurrence, so
   repeated `use_profile` keys silently collapsed last-wins (session log §9.8).
   `use_profile` occurrences are now accumulated in first-appearance order with
   duplicates dropped, then stored as `ListIR` of `StringIR` (a single occurrence
   keeps `StringIR` representation for back-compat). Non-`StringIR` values keep
   existing behavior (deferred clear `ValueError` from `_extract_profile_refs`).
   No other key accumulates — the fix is scoped to `use_profile`.
2. **`chord/ir/builder.py` — `build_file_ir` split-declaration collation.**
   `profile_refs` concatenation (`[*existing, *new]`) could duplicate refs across
   collated legacy split declarations; both persona and cluster merges now use the
   new order-preserving `_merge_profile_refs` helper (same defect class,
   acceptance criterion C).
3. **No raising change required.** `raise_persona_to_chord` already emits one
   `use profile "<ref>"` line per ref in order (`chord/ir/raising.py`).

### 12.3 Acceptance Criteria Mapping

| Criterion | Status | Evidence |
|---|---|---|
| A. Config-only extraction | ✅ (pre-existing) | Structurally enforced: `personaCognitionField` has no `useProfileField`/`identityField`/`governanceField`; `test_metadata_extracted_exclusively_from_config` |
| A. Profile precedence (P-1) | ✅ (pre-existing) | `test_profile_config_wins_over_cognition`, `test_profile_cognition_fallback` |
| A. Transitive + ordered uses merge | ✅ (pre-existing) | `test_uses_merge_is_transitive_and_ordered` |
| A. Conflicts under `overrides["_conflicts"]` | ✅ (pre-existing) | `test_uses_conflict_recorded_under_reserved_namespace` |
| A. Resolved-form cognition/config | ✅ (pre-existing) | `test_unified_persona_lowers_all_sections` (merged fields from Base) |
| B. Resolved-form raising, no uses | ✅ (pre-existing) | `test_raising_emits_fully_resolved_persona` |
| B. Provenance-gated metadata raising | ✅ vacuous | No injection path into `PersonaIR` exists yet (tagging lands K.5/K.6); raising emits only authored/derived state by construction. Tag-time filter documented in ADR-0091. |
| B. `_conflicts` never raised | ✅ (pre-existing) | `test_raising_emits_fully_resolved_persona` (`assertNotIn("_conflicts", raised)`) |
| B. `raise₂ == raise₁` | ✅ (pre-existing + extended) | `test_round_trip_determinism`, `test_use_profile_round_trip_stable` |
| C. Duplicate collapse | ✅ **NEW** | `TestUseProfileCollapseK3` (5 tests: collapse order, `map_fields` ListIR, split-merge dedup, round-trip stability, cognition-only profile raised into config) |
| D. Test suite | ✅ | 97 passed (4 persona/IR suites) + 51 passed (adjacent builder/parser suites) + chord-sanity 70/70 |

### 12.4 Validation Results

| Check | Command | Result |
|---|---|---|
| Persona/IR suites | `pytest tests/unit/test_persona_unified_grammar.py tests/unit/test_persona_effective_envelope.py tests/unit/test_ir_persona_cluster_builder.py tests/unit/test_ir_effective_builder.py -q` | **97 passed** (15 unified-grammar incl. 5 new K.3 + 13 K.2 + 7 legacy cluster + 62 effective-builder) |
| Adjacent builder/parser suites | `pytest tests/unit/test_ir_builder.py tests/unit/test_ir_file_builder.py tests/unit/test_parser_profiles_postures_x571.py -q` | **51 passed** |
| Fixture sanity gate | `chord-sanity tests/` | **70/70 passed** |

Observed-scope note (no action taken): chorus/scena/assembly bodies iterate raw AST
dicts and append `use_profile` per occurrence outside `map_fields`; they are NOT
persona grammar and were deliberately left untouched (K.3 scope boundary).

### 12.5 Documentation Updates (this phase)

- Spec (`docs/design/persona/Batch-K-Persona-Grammar-Hardening-Spec.md`): new §5.5
  "Use-Profile Collapse (K.3 — §9.8 drift fix)" — order-preserving, duplicate-free,
  stable list semantics, representation rule, implementation surface, round-trip
  stability. No section renumbering.
- Session log §10.3: K.2-R1..R4 rulings flipped to CONFIRMED (user, 2026-09-23).

### 12.6 Halt-Clause Status

The K.3 halt-on-contradiction/ambiguity clause never triggered: no addendum
conflicts, no nondeterminism observed, and no grammar or runtime-hydration change
was required by the fix.

---

## 13. Phase K.4 — Runtime Hydration Integration

### 13.1 K.4 Mandate (user opening prompt, binding)

- Hydrate `persona_cognition` / `persona_config` from fully resolved surfaces (no
  `uses`, no injected metadata); preserve config precedence for profile (P-1).
- Hydrate `persona_overrides` excluding `"_conflicts"`, preserving deterministic order.
- Hydrate `persona_imports` / `persona_inheritance` / `persona_visibility` /
  `persona_capabilities` from resolved EffectiveIR fields — no grammar-surface changes.
- Runtime persona deterministic: same PersonaIR → same RuntimePersona; same EffectiveIR
  → same RuntimePersona; round-trip stable (`raise₂(lower₂(persona)) → hydrate ==
  hydrate₁`).
- Hydration MUST NOT modify `PersonaIR` or `EffectiveIR`.
- Provenance handling (Addendum 6): AUTHORED → hydrate; DERIVED → hydrate if safe;
  INJECTED → never hydrate. Provenance tagging itself remains deferred to K.5/K.6.
- Scope: NO grammar changes (gate CLOSED), NO provenance implementation (K.5/K.6), NO
  cluster grammar unification (ECOS), NO EffectiveIR schema changes.

### 13.2 Implementation

**`chorais/runtime/hydration.py`** (all K.4 additions; Batch I surfaces untouched):

1. New frozen, slots `RuntimePersona` dataclass — name, version, cognition, config,
   identity, governance, compatibility, profile, overrides, imports, inheritance,
   visibility, capabilities, ordering_index (default 0). `__post_init__` wraps the
   surface dicts in `MappingProxyType` via `object.__setattr__`; `persona_id` and
   `configuration` (merged config + identity + governance + compatibility + profile
   view) are derived properties; `to_canonical_dict()` / `to_canonical_json()` are
   sorted-key canonical forms matching `RuntimeScena` style.
2. `hydrate_persona(persona_ir, *, ordering_index=0)` — persona path; hydrates the
   resolved `PersonaIR` surfaces.
3. `hydrate_persona_effective(persona_effective_ir, *, ordering_index=0)` — effective
   path; the seven `persona_*` envelope fields hydrate directly; identity/governance/
   compatibility mirror the envelope-resolved metadata via `value_to_python`.
4. `hydrate(..., persona_effective_ir=None)` — optional kwarg; embeds the built
   `RuntimePersona` into `RuntimePersonaContext.runtime_persona`. A persona-key mismatch
   raises `PersonaHydrationError`. Legacy flows (no kwarg) keep the exact Batch I
   canonical shape — the `runtime_persona` canonical key appears only when embedded.
5. Defensive filter: `overrides["_conflicts"]` is excluded at hydration even if present
   (K.2 guarantees `persona_overrides` already excludes it).
6. Deep-copy discipline: hydration never mutates `PersonaIR`/`PersonaEffectiveIR`
   (verified by repr-snapshot tests).

**`tests/test_hitl_3_batch_k_runtime_hydration.py`** (23 tests, classes A–D):
hydration correctness (surfaces, `_conflicts` exclusion, override order, P-1
precedence, dedicated profile field, merged configuration, read-only surfaces),
determinism (same-IR determinism, cross-path seven-surface + profile equality,
round-trip stability, canonical JSON, ordering index, context default), safety (no
`uses` surface, authored key-set parity, no IR mutation), scena integration (embedding,
key-mismatch error, Batch I shape preservation, scena-level determinism).

### 13.3 Clarifications & Rulings (K.4-Q1..Q4 → K.4-R1..R4, user 2026-09-23)

| ID | Question | Ruling (binding) |
|---|---|---|
| K.4-R1 | Provenance class of default-profile envelope metadata (`owner`, `auditability`, `risk_class`, `provider_tier`)? | **(a) DERIVED** — composition over authored profile surfaces from the profile registry, deterministic, safe to hydrate. Future provenance tags: `derived`, not `injected`. |
| K.4-R2 | Cross-path canonical equality given metadata superset? | **(a)** Equality holds on the **seven persona surfaces + profile**; metadata surfaces are intentionally a superset on the effective path. Do NOT stop injection (K.2-scoped change, out of K.4 scope). |
| K.4-R3 | Contingency if default-profile metadata were INJECTED? | **Moot** — R1 rules it DERIVED; no structural authored-metadata field or exclusion list required; enforcement comes via K.5/K.6 provenance tagging. |
| K.4-R4 | Profile naming for K.4 fixtures/tests? | **Canonical fixture profiles only** (`base@1.0`, `regulated@1.0`, `org-overrides@1.0`, `chorais@1.0`, `broken-posture@1.0`); no new profile declarations. |

### 13.4 Finding — Default-Profile Envelope Injection (recorded, no action)

`EffectiveIRBuilder._resolve_governance_envelope` injects the default profile
`chorais@1.0` into EVERY persona envelope when no `use profile` refs exist
(`chord/ir/effective_builder.py`: `_DEFAULT_PROFILE_REF` L317, injection L1000–1002,
unconditional invocation L2181). Verified probe: a persona with no refs and no inline
blocks receives envelope identity `{owner: "chorais"}`, governance
`{auditability: "strict", risk_class: "medium"}`, compatibility
`{provider_tier: "standard"}`.

**Impact:** the metadata surfaces diverge for ALL personas between the persona path
(authored blocks only) and the effective path (authored + derived superset) — the
earlier K.2 handoff claim of cross-path equality for profile-less personas is
falsified. **User ruling K.4-R2 accepts this as design intent**: authored keys survive
envelope resolution with authored values (inline wins); tests assert seven-surface +
profile canonical equality and metadata superset; no injection stop is made (K.2
schema/behaviour change, out of K.4 scope). Classified DERIVED (K.4-R1); provenance
tagging lands K.5/K.6.

### 13.5 Acceptance Criteria Mapping

| Criterion | Status | Evidence |
|---|---|---|
| A. Resolved cognition/config hydration | ✅ | `test_persona_hydrates_all_surfaces`, `test_effective_path_hydrates_envelope` (merged Base fields) |
| A. No `uses` surface | ✅ | `test_no_uses_surface` (dataclass field check + `hasattr`) |
| A. `_conflicts` never hydrated | ✅ | `test_overrides_exclude_conflicts_namespace` (both paths) |
| A. Profile precedence (P-1) | ✅ | `test_profile_precedence_config_wins`, `test_dedicated_profile_field_hydrates` |
| A. identity/governance/compatibility hydrated | ✅ | persona path: authored blocks; effective path: envelope mirrors |
| B. Same PersonaIR → same RuntimePersona | ✅ | `test_same_persona_ir_is_deterministic` |
| B. Same EffectiveIR → same RuntimePersona | ✅ | `test_same_effective_ir_is_deterministic` |
| B. Round-trip stability | ✅ | `test_round_trip_hydration_stability` |
| C. No injected metadata surfaced | ✅ | `test_no_injected_metadata_surfaces` (key-set parity with authored IR) |
| C. No IR mutation | ✅ | `test_hydration_does_not_mutate_persona_ir`, `test_hydration_does_not_mutate_effective_ir` |
| D. Scena integration | ✅ | `TestScenaPersonaIntegration` (embed, mismatch error, Batch I shape, scena determinism) |
| D. Test suite green | ✅ | 23/23 K.4 suite (see §13.6) |

### 13.6 Validation Results

| Check | Command | Result |
|---|---|---|
| K.4 suite (was 14/22 pre-rulings) | `pytest tests/test_hitl_3_batch_k_runtime_hydration.py -q` | **23 passed** (22 original + 1 new dedicated-profile test) |
| Targeted regression (11 suites) | `pytest tests/test_hitl_3_batch_k_runtime_hydration.py tests/unit/test_persona_unified_grammar.py tests/unit/test_persona_effective_envelope.py tests/unit/test_ir_persona_cluster_builder.py tests/unit/test_ir_effective_builder.py tests/unit/test_ir_builder.py tests/unit/test_ir_file_builder.py tests/unit/test_parser_profiles_postures_x571.py tests/test_hitl_3_batch_i_runtime_hydration.py tests/test_hitl_3_batch_i_execution_envelope.py tests/test_hitl_3_batch_i_runtime_validation.py -q` | **220 passed** |
| Fixture sanity gate | `chord-sanity tests/` | **76/76 passed** (70 baseline + 6 new K.4 fixtures) |
| New fixture gate | `chord-sanity tests/fixtures/persona/` | **6/6 passed** |

### 13.7 Fixtures & Documentation Updates (this phase)

**New chord fixtures (`tests/fixtures/persona/`, all round-trip green):**

- `unified_persona_full.chord` — all seven surfaces + uses + overrides + imports +
  inheritance + visibility + capabilities + dedicated `profile:` + `use profile` ref.
- `persona_uses_transitive.chord` — transitive, declaration-ordered uses merge.
- `persona_uses_conflicts.chord` — uses-conflict recorded under `overrides["_conflicts"]`.
- `persona_profile_refs.chord` — `use profile` duplicate collapse (§9.8 fix, fixtures
  use canonical profile names per K.4-R4).
- `persona_visibility_imports.chord` — public/private visibility + persona imports.
- `persona_hydration_scena.chord` — persona declarations coexisting with scena
  scaffolding and `uses { persona Analyst@1.0 as analyst }` (Batch I surface).

**Docs:**

- Spec §7.0.1 rewritten as **delivered** K.4 hydration semantics (RuntimePersona,
  both hydration entry points, scena embedding contract) and new §7.0.2 recording the
  cross-path semantics (K.4-R2) and the default-profile injection finding (K.4-R1)
  with evidence. No section renumbering.
- ADR-0090: new "Runtime Hydration Envelope (K.4)" note under Decisions.
- Session log §13 (this section).

### 13.8 Halt-Clause Status

The K.4 halt-on-contradiction/ambiguity clause never triggered: no addendum conflict,
no nondeterminism, no grammar change required, no cluster unification pressure, and
the metadata-superset question was resolved by user rulings K.4-R1/R2 before any
structural change was made.

**K.4 out-of-scope observations (recorded for appraisal, no action taken):**

- Pre-existing failures elsewhere (NOT K regressions, unchanged from K.3 baseline):
  runtime replay error-code tests, `capture_error()` arity, stdlib loader tests;
  `builder.py` diagnostics noise at L928/L2891.
- `PersonaEffectiveIR.profile` hydrates only from the dedicated `persona_ir.profile`
  field (`effective_builder.py` L2199); `use profile` refs reach runtime only via
  `governance_envelope.profiles` (K.2-R3 — no `profile_refs` mirror on RuntimePersona).

---

## 14. Phase K.5/K.6 — Provenance Tagging & Provenance-Aware Enforcement

### 14.1 K.5/K.6 Mandate (user unified opening prompt, binding)

Implement the full Addendum 6 provenance model in one pass:

- Three provenance classes — AUTHORED (written by the persona author), DERIVED
  (deterministically computed from authored metadata via composition: uses
  merge, profile/posture resolution, capability propagation, conflict records,
  bundle synthesis), INJECTED (system-side overlays: registry/org policy/
  security posture/environment bindings/capability gating).
- Provenance tagging via the ValueIR tag `provenance:
  "authored" | "derived" | "injected"`; namespace representation MAY be used
  internally but MUST NOT replace the tag (P-3).
- Provenance-aware enforcement: raising, EffectiveIR envelope construction and
  runtime hydration emit/envelope/hydrate AUTHORED + safe DERIVED only; INJECTED
  is never raised, never enveloped, never hydrated.
- Grammar gate CLOSED; no cluster unification; no `uses` reconstruction; no
  profile registry changes.

### 14.2 Halts Requested and Rulings Received (binding)

The design raised one genuine classification ambiguity; user ruled before any
implementation:

| Ruling | Question | Decision |
|---|---|---|
| **K.5-Q1** | Provenance class of posture defaults (`governance.retention` from standard@1.0/strict@1.0) | **(b) DERIVED** — posture resolution is composition over authored profile surfaces, consistent with K.4-R1; INJECTED stays reserved for genuine org/tenant/env/gating overlays (none exist in lowering today; enforcement is defensive only) |
| **K.5-Q2** | Tag visibility/serialization surface | **Compile-time, in-memory only** — `ValueIR.provenance` with `compare=False, repr=False`; excluded from equality, repr and canonical serialization; Batch I shapes untouched (~500 existing tests stay green) |
| **K.5-Q3** | Enforcement surface | **Three persona exits only** — `build_effective_persona` (PersonaEffectiveIR), `raise_persona_to_chord`, `RuntimeHydrationLayer`; assembly/cluster/scena envelopes receive tags but no strip (ECOS-scoped) |

Standing rulings still in force: P-1 (profile precedence config wins), P-2
(`_conflicts` record schema), P-3 (ValueIR tag over namespaces), K.4-R1
(default-profile envelope metadata = DERIVED), K.4-R2 (cross-path canonical
equality on the seven surfaces + profile; effective-path metadata superset by
design), K.4-R4 (fixtures use canonical profiles only).

### 14.3 Implementation (what was delivered)

**`chord/ir/types.py` — tagging infrastructure (K.5):**

- `ValueIR` converted from marker class to `@dataclass(slots=True)` carrying
  `provenance: str = field(default=PROVENANCE_AUTHORED, kw_only=True,
  compare=False, repr=False)` — positional subclass construction preserved
  (`StringIR("x")`), equality/repr provenance-blind (K.5-Q2).
- Constants `PROVENANCE_AUTHORED`/`PROVENANCE_DERIVED`/`PROVENANCE_INJECTED`.
- Helpers: `is_injected(value)`, `tag_derived(value)` (deep-copy + tag),
  `tag_derived_mapping(mapping)`, `strip_injected_values(mapping)` (entry-level
  filter).

**`chord/ir/builder.py` — lowering tags (K.5):**

- `_resolve_persona_uses_for`: uses-merged cognition/config values are stored
  via `tag_derived(v)` — deep-copy + DERIVED tag, which also fixes a latent
  aliasing defect (merged values previously shared ValueIR instances with the
  ref persona's authored graph).
- Uses-conflict records (cognition + config paths) and the assembled
  `overrides["_conflicts"]` list are tagged DERIVED; candidate values inside
  records keep their original (authored) tags.

**`chord/ir/effective_builder.py` — envelope tags + persona exit (K.5/K.6):**

- `_extract_profile_blocks` emits DERIVED-tagged copies of profile identity/
  governance/compatibility/metadata blocks (new `_tagged_map_entries` helper;
  profile registry values are never mutated in place).
- `_apply_posture_defaults`: posture-default values filled into absent keys
  are tagged DERIVED (K.5-Q1).
- `build_effective_persona`: the stored `governance_envelope` is rebuilt via
  new `_strip_envelope_injected` (entry-level strip on every block) and the
  `persona_*` mirrors plus metadata mirrors exclude INJECTED entries
  (deep-copy isolation preserved). Inline authored values remain AUTHORED and
  win over profile values (P-1 lineage). The governance-metadata bridge still
  receives the unstripped envelope (system-side machinery, not the persona
  exit).

**`chord/ir/raising.py` — raising exit (K.6):**

- `raise_persona_to_chord` reads every raiseable surface (cognition, config,
  identity/governance/compatibility, inheritance, visibility, imports,
  capabilities, overrides) through `strip_injected_values` views; derived
  values ARE raised (resolved-form mandate); `_conflicts` remains never-raised.
  Output is byte-identical to the pre-K.5 raiser for all lowering-reachable
  inputs.

**`chorais/runtime/hydration.py` — hydration exit (K.6):**

- `_build_runtime_persona` (shared by `hydrate_persona` and
  `hydrate_persona_effective`, hence also the scena embedding path) strips
  INJECTED entries from all ten surfaces before `value_to_python`; module and
  method docstrings updated to delivered-state (tags are in-memory only and
  never reach canonical serialization).

### 14.4 Acceptance-Criteria Mapping (opening prompt §6)

| Criterion | Status | Evidence |
|---|---|---|
| A. Every ValueIR has a provenance tag | ✅ | `ValueIR` field with default `authored`; parser-authored values assert `authored` |
| A. Lowering classifies authored/derived correctly | ✅ | uses merge + transitive re-tagging + `_conflicts` records tested derived; own values stay authored |
| A. Derived includes default-profile resolution | ✅ | chorais@1.0 owner/auditability/provider_tier asserted derived (K.4-R1 lineage) |
| A. Posture defaults derived | ✅ | `retention` asserted derived + hydratable (K.5-Q1) |
| A. Injected excluded from PersonaIR exits | ✅ | envelope strip + stripped mirrors + stripped raising/hydration views |
| B. Raising emits authored + safe derived only | ✅ | derived values ARE raised; synthetic INJECTED entries excluded across all surfaces |
| B. EffectiveIR excludes injected | ✅ | `_strip_envelope_injected` + stripped mirrors (`_conflicts` never mirrored since K.2) |
| B. Hydration excludes injected | ✅ | both paths (`hydrate_persona`, `hydrate_persona_effective`) verified with synthetic injected entries |
| B. Round-trip determinism (authored + safe derived) | ✅ | `raise₂ == raise₁` text; per-stage tag determinism; re-parse yields authored tags deterministically (resolved-form collapse) |
| C. No registry/org/security metadata surfaces | ✅ | nothing injects in lowering today; strip is defensive at all three exits |
| C. No uses reconstruction / no grammar changes | ✅ | raising still emits resolved form; grammar gate CLOSED |
| D. Test suite | ✅ | 25/25 new provenance suite (tagging, enforcement, determinism, serialization safety) |

### 14.5 Validation Results

| Check | Command | Result |
|---|---|---|
| K.5/K.6 provenance suite (new) | `pytest tests/unit/test_persona_provenance_k5.py -q` | **25 passed** |
| Targeted regression (11 suites + new) | `pytest tests/test_hitl_3_batch_k_runtime_hydration.py tests/unit/test_persona_provenance_k5.py tests/unit/test_persona_unified_grammar.py tests/unit/test_persona_effective_envelope.py tests/unit/test_ir_persona_cluster_builder.py tests/unit/test_ir_effective_builder.py tests/unit/test_ir_builder.py tests/unit/test_ir_file_builder.py tests/unit/test_parser_profiles_postures_x571.py tests/test_hitl_3_batch_i_runtime_hydration.py tests/test_hitl_3_batch_i_execution_envelope.py tests/test_hitl_3_batch_i_runtime_validation.py -q` | **245 passed** (220 baseline + 25 new) |
| Fixture sanity gate | `chord-sanity tests/` | **76/76 passed, 0 errors** (no new fixtures — provenance is not grammar-visible) |

### 14.6 Documentation Updates (this phase)

- Spec §10.5 (new): provenance delivery record — tagging points table, three
  enforcement exits, rulings applied, round-trip note, validation. No section
  renumbering; §10.3's deferral remains historical.
- ADR-0090: new "Provenance Tagging & Enforcement Delivery (K.5/K.6)" note.
- ADR-0091: K.5/K.6 delivery note appended to the Addendum 6 provenance
  section (grammar-visibility statement).
- Session log §14 (this section) + §11 stamp.

### 14.7 Halt-Clause Status

The K.5/K.6 halt-on-contradiction/ambiguity clause triggered exactly once,
during design: posture-default classification (K.5-Q1) was genuinely
ambiguous between DERIVED and INJECTED. The user ruled (b) DERIVED before any
implementation began; K.5-Q2 (tag visibility) and K.5-Q3 (enforcement surface)
were ruled in the same pass. No addendum conflicts, no nondeterminism, no
grammar change, no cluster unification pressure arose during implementation.

**Out-of-scope observations (recorded for appraisal, no action taken):**

- Pre-existing failures elsewhere (NOT K regressions, unchanged from the
  K.3/K.4 baseline): runtime replay error-code tests, `capture_error()` arity,
  stdlib loader tests; `builder.py` diagnostics noise at L928/L2891.
- Test-authoring note: the hardened grammar requires config keys in block or
  colon form (flat scalars like `max_tokens 4096` do not parse) and the
  standard@1.0 posture requires `governance.risk_class = medium`, so inline
  governance overrides in tests must avoid required keys (auditability is
  overridable; risk_class is not).
## 15. Full-Suite Test Failure Categorization (post-K.5/K.6 validation sweep)

**Date:** 2026-09-23  
**Trigger:** user directive — categorize the `chord-test-all` full-suite failures
(many previously waved off as "pre-existing") so they can be appraised
pre-existing vs Batch-K-attributable.

### 15.1 Inputs & Method

- Source report: `testsuite-k4-failed.json` (plain-text runner report, despite
  the extension): 15,691 executed / 15,526 passed / **122 FAILED** /
  **3 TIMEOUT** / **40 ERROR** / 17 skipped — **165 failure records** parsed
  and clustered by normalized first-error signature.
- Attribution evidence: an isolated git worktree at commit **`3847a9c`**
  ("Files moved" — the pre-Batch-K baseline; HEAD has since moved to
  `e07ce57` via `dd2f67a`) with import-resolution verified to load
  `chord.*`/`chorais.*` from the worktree.
- 28 representative failing test files re-run in **both** trees
  (main working tree vs `3847a9c`): **identical outcomes in every case.**
  The 40 ERROR files were additionally run collection-only to recover real
  signatures (the runner report captures no traceback for ERROR records).

### 15.2 Failure Taxonomy (record-level, 165 total)

| # | Category | Records | Status | Root cause / signature | Attribution |
|---|---|---|---|---|---|
| 1 | Runtime circular import — `RuntimeRegistryHub` | 36 | ERROR | `chorais/execution/hub.py` ↔ `chorais/runtime/__init__.py` ↔ `execution_engine.py`; import-order-dependent | **Pre-existing** (verified pre-K identical) |
| 2 | Runtime circular import — `ProviderExecutionRuntime` variant | 1 | ERROR | `chorais/execution/provider/__init__.py` ↔ `scena_invocation`/`provider_runtime` | **Pre-existing** (verified) |
| 3 | Orphaned round-trip fixtures (`chord_file_path`, `chord_file` not found) | 2 | ERROR | `test_roundtrip_g2b.py`, `test_roundtrip_validation_g26.py` — fixture generators lost in the "Files moved" commit | **Pre-existing** (verified) |
| 4 | Stdlib loader load-all errors | 1 | ERROR | `test_stdlib_loader.py` 22 pass / 26 errors — checked-in `standard_library/` chord sources | **Pre-existing** (recorded at K.2 §10.5; verified) |
| 5 | Runner 30s file timeouts | 3 | TIMEOUT | `test_routing_schema_integration_x27.py`, `test_hitl_1_batch_b.py`, `test_providers_dark.py` (network/heavy-runtime) | **Environment/runtime** — no K surface |
| 6 | Snapshot authority unwired (`get_runtime_snapshot`) | 16 | FAILED | `scena_executor._capture_snapshot` → `TypedSnapshotAuthorityError` | **Pre-existing** (verified x116/x1211) |
| 7 | Hardened grammar vs checked-in chord sources (incl. error-message goldens, G4 with-blocks) | 15 | FAILED | `ChordParseError: mismatched input` on `standard_library/` + fixture chord files | **Pre-existing** (recorded at K.2 §10.5; verified 4 files) |
| 8 | Scena merge/stage/emitter/validation API drift | 13 | FAILED | `'list' object has no attribute 'items'`, `ScenaMergeError`, stage-graph `ValueError not raised` | **Pre-existing** (verified `test_scena_h3_merge`, stage-graph) |
| 9 | CLI/verification command surfaces | 14 | FAILED | argparse errors, `chord explain` pipeline, nested-traceback golden assertions | **Pre-existing** (verified `test_cli_cluster_resolution`, `test_golden_cli`) |
| 10 | Web/live/mesh/security endpoints | 19 | FAILED | 404 vs 200, websocket kwarg `TypeError`s, rate-limit/plugin-rbac asserts | **Domain: web runtime** — zero K surface overlap |
| 11 | Distributed chaos/safety/schema/rbac | 10 | FAILED | `assert False`, `ValueError: Expected a BaseException`, comparison `TypeError`s | **Domain: distributed runtime** — no K surface overlap |
| 12 | Docs/meta goldens (docs-site, canon-status, examples) | 10 | FAILED | missing docs pages, `KeyError`s, `FileNotFoundError` canon artifacts | **Pre-existing** (verified canon-status batch) |
| 13 | Golden/digest snapshot drift (IR dumps, x710 wiring, stability envelope) | 11 | FAILED | digest `==`/`!=` mismatches | **Pre-existing** (verified all three) |
| 14 | IR test outdatedness (chorus-IR naming, `timeout`→`default_timeout`, ingestion `ChordIRError`) | 4 | FAILED | tests expect `FullSuite@1.0` vs fixture `@1.0.0`; `timeout` vs `default_timeout` | **Pre-existing** (verified all three) |
| 15 | Runtime replay/error-code + `capture_error()` arity | 2 | FAILED | recorded pre-existing class (§10.5) | **Pre-existing** (verified) |
| 16 | Runtime misc (bootstrap arity, provider registry, capability hash, import graph, stress metadata) | 7 | FAILED | assorted single-signature records | **Domain: runtime/providers** — no K surface overlap |
| 17 | Runner isolation flake | 1 | FAILED | `test_runtime_replay_engine_x8133.py` — **passes 11/11 standalone in BOTH trees**; fails only under `--max-workers 8` parallelism | **Flake**, not a code failure |

### 15.3 Attribution Verdict

**Zero of the 165 failure records are attributable to Batch K.** Every
multi-record class (categories 1–14) was verified identical at the pre-K
baseline `3847a9c`; the remainder map by signature to domains Batch K never
touched (runtime hub wiring, web endpoints, distributed runtime, providers,
docs, CLI). No failure signature references persona lowering, raising,
PersonaIR/EffectiveIR, provenance, or hydration — the K.5/K.6 modified
surfaces (`chord/ir/types.py`, `builder.py`, `effective_builder.py`,
`raising.py`, `chorais/runtime/hydration.py`) are clean.

The two runner runs also differ slightly (2 vs 3 timeouts; 29 fewer tests
executed in the failure-only rerun), consistent with environment-dependent
flake/timeout nondeterminism rather than code drift.

### 15.4 Recommended Dispositions (for user decision; NOT Batch K scope)

1. **Runtime circular imports (37 records — highest impact, ~22% of failures):**
   dedicated remediation ticket to fix import order between
   `chorais.execution.hub`, `chorais.runtime`, and
   `chorais.execution.provider`. Single fix unblocks ~10% of the suite.
2. **Orphaned round-trip fixtures (2):** reattach the `chord_file_path` /
   `chord_file` fixture generators lost in the "Files moved" commit — these
   are the G2.6/G2b round-trip gates and should be restored.
3. **Stdlib chord-source migration (categories 4 + 7, 18 records):** already
   flagged at K.2 §10.5 — migrate `standard_library/` and checked-in fixture
   chord files to the hardened grammar.
4. **Snapshot authority wiring (16):** runtime feature gap — remediation
   ticket for `get_runtime_snapshot` hub API.
5. **Web/distributed/docs/CLI classes (53 records):** batch test-refresh
   tickets per domain.
6. **Flake (1):** rerun `test_runtime_replay_engine_x8133.py` isolated or mark
   isolation-sensitive.

### 15.5 Halt-Clause Status

No halt condition triggered: no K-attributable failure, no ambiguity, no
grammar change pressure, no determinism violation. Scratch analysis tooling
(`tmp_*.py`, raw capture) removed after recording; the pre-K worktree
(`.wt-prek` @ `3847a9c`) retained until appraisal is acknowledged.

---

## 16. Pre-Existing Failure Remediation — Categories 1–4 (user-directed)

**Date:** 2026-09-23  
**Trigger:** user directive following §15 appraisal — fix four pre-existing
failure categories (circular imports, scena drift, CLI/verification surfaces,
docs/goldens + digest drift), raising impasses where a fix would materially
change test intent.

### 16.1 Category 1 — Runtime circular imports (37 ERROR records → 0)

Reproduced root-cause chain:

    tests/* → chorais.execution.hub (mid-init at hub.py:108)
      → chorais.runtime.governance_defaults → chorais/runtime/__init__.py:15
      → .execution_engine → `from chorais.execution.hub import RuntimeRegistryHub`
      → ImportError (partially initialized module)

**Fix (single file, `chorais/runtime/__init__.py`):** deferred the only two
eagerly-imported runtime submodules that close the cycle — `.execution_engine`
(imports `chorais.execution.hub`) and `.scena_executor` (imports
`scena_invocation` → `provider_runtime` → `chorais.execution.provider`) —
behind PEP 562 `__getattr__` via a `_DEFERRED_EXPORTS` map. The pre-existing
legacy-surface `__getattr__` fallback is preserved and consulted second.
Public API preserved: `from chorais.runtime import ExecutionEngine|ScenaExecutor|…`,
module attribute access, and direct submodule imports verified in fresh
interpreters for all four entry orders (hub-first, runtime-first,
provider-path, orchestrator-first). No changes to `hub.py`,
`execution_engine.py`, `provider_runtime.py`, `scena_invocation.py`, or any
symbol binding.

**Validation:** collection-only on all 41 previously-ERROR files → 445 tests
collected, zero errors (was: ImportError on every file under the per-file
runner). Full run of the 41 files → 445 tests: 442 passed + 3 remediated
stragglers (§16.2).

### 16.2 Straggler remediations within category-1 files

1. **`tests/full_pipeline/test_full_pipeline_harness_x490.py`** — expected hub
   category list was stale: the hub legitimately exposes `pipe_chains`
   (`chorais/execution/hub.py:150,233,271`; already pinned by
   `tests/golden/governance/test_x710_contract_wiring_golden.py:94`). Added
   `pipe_chains` to the expected list. Test intent (deterministic wiring of
   all categories) unchanged and coverage strengthened.
2. **`tests/test_roundtrip_g2b.py` + `tests/test_roundtrip_validation_g26.py`**
   (§15 category 3 — orphaned `chord_file_path`/`chord_file` fixtures): these
   are G.2-era script-style validators whose `main()` drivers pass a path
   argument to a function pytest misreads as a fixture, with no assertions.
   Retrofitted pytest-natively while preserving the script drivers verbatim:
   core functions renamed to `roundtrip_file_check` / `roundtrip_check`, a
   parametrized test added over the exact corpora the drivers use (g2b:
   10-fixture list filtered to existing files → 2; g26: `tests/**/*.chord` →
   76), asserting the same success criterion the drivers already apply to
   compute their exit codes. Temp-file writes moved from hardcoded
   `/tmp/roundtrip_test.chord` to pytest `tmp_path` (parallel-runner collision
   safety); drivers keep the old default. Both drivers re-verified post-edit
   (2/2 and 76/76). §15 disposition #2 (restore round-trip gates) is satisfied
   by retrofit — the original fixture generators were lost with the
   "Files moved" commit and the corpus is now generated inline.

### 16.3 Category 2 — Scena merge/stage/emitter API drift (13 records) — 0 remaining

Delegated implementation agent (Agent A). Five files retrofitted to current
merge/emitter semantics with zero implementation changes, zero removals, zero
impasses: `tests/test_scena_h3_merge.py` (stages as dicts keyed by stage id;
fragment maps keyed `name@version`), `tests/unit/test_scena_emitter.py`
(field-by-field structural compare; pins new provenance annotations
`origins`/`merge_report`/`block_presence`),
`tests/unit/test_scena_ir_stage_graph_x5337.py` (ValueError asserted at
post-merge location `chorais/scena/ast.py:248-253`),
`tests/scena/validation/test_transition_validation_x5102.py`
(persona→cluster transitions legal per J.3 §4B.2; test renamed, rule still
pinned), `tests/scena/validation/test_validation_regression_x5109.py`
(snapshots regenerated via `UPDATE_SNAPSHOTS=1`; fixture `custom.accel` →
`accelerator` since `custom.` no longer parses under frozen grammar). 374
passed combined.

### 16.4 Category 3 — CLI/verification command surfaces (14 records) — 0 remaining

Delegated implementation agent (Agent B). Implementation: re-added
`chord fmt/lint/graph` to `chord/cli.py` (sanctioned by ADR-0081 + B3.4.SPLIT
migration table); fixed `cognition/ui/cli.py` enum-attribute misuse
(`UnifiedOutputFormatter(output_format=…).output(...)`); renamed bare
`strategy {` → `strategic {` in 7 `standard_library/` chord files (reserved
qualifier token); rewrote all 30 `ecosystem/scena-pattern-library/*/templates/*.scena.chord`
to sanctioned grammar; retrofitted `tests/unit/test_cli_output_wrapper_x55f_p2.py`
to the current emoji-formatter envelope. Zero impasses, zero removals. 37
passed + 65/2/57 regression sanity. Side observations recorded, not fixed:
`tests/mvp/cli/test_cli_golden_x104.py` pins the pre-ADR-0081 surface;
`test_xm7_full_system_validation` pins an old `chord run` stderr contract.

### 16.5 Category 4 — Docs/meta goldens + digest drift (21 records) — 1 impasse

Delegated implementation agent (Agent C; first attempt died mid-run and was
respawned with a state-recovery brief). Final aggregate: 79 passed + 33
subtests, 1 failed (the impasse below). Per-file:

- `tests/meta/test_canon_status_generation_x4113.py` ✅ session log re-homed;
  `scripts/generate_canon_status.py` `DEFAULT_LOG_PATH` matched.
- `tests/mvp/docs/test_docs_site_dark_x106.py` + `_golden_x106.py` ✅
  `ensemble/docs/site_builder.py` rebuilt from stub; docs example paths
  re-homed to `docs/examples/…`.
- `tests/mvp/examples/test_examples_golden_x107.py` ✅ NATOS identity fields
  excluded from determinism compare; `[diag]` banner JSON extraction.
- `tests/unit/test_docs_scena_ingestion_stability_x81l.py` ✅ docs path
  `docs/specs` → `docs/spec`.
- `tests/mvp/test_xm7_documentation_examples.py` ✅ `DOC_ROOT` → `docs/spec`.
- `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` ✅ pinned
  IR digests verified against **two separate interpreters with different
  `PYTHONHASHSEED`s — byte-identical dumps**; digests carry ADR-0090
  Addendum-6 provenance tags; **no regeneration needed**.
- `tests/golden/governance/test_x710_contract_wiring_golden.py` ✅ snapshot
  gained `clusters:Review@1.0.0` + `personas:Analyst@1.0.0` federation keys
  (Batch K dual `@1.0`/`@1.0.0` registry keys).
- `tests/test_golden_errors.py` ✅ two goldens regenerated from actual
  exceptions: `ir_error.json` fixture had a chorus so the current
  `ChordIRError` contract is "no scena AND no chorus" (default-scena
  back-compat, `chord/bootstrap/chord_to_scena.py:120-238`) — fixture changed
  to `assembly Main@1.0 {}` and golden regenerated; `parse_error.json` line
  8→9 (leading `// @expect_parse_error` comment added at `7be1512` shifted the
  offending token; parser listener unchanged) — golden regenerated.
- `tests/unit/test_stability_envelope_x27.py` ⛔ **impasse — not touched**
  (§16.6).

### 16.6 Impasse for user ruling — stability-envelope `canonical_hash()`

- **Test:** `tests/unit/test_stability_envelope_x27.py::TestSubsystemEnvelope::test_subsystem_envelope_canonical_hash`
- **Issue:** `canonical_hash()` is seeded by wall-clock `created_at`, so
  logically identical envelopes hash differently and digests differ across
  pytest runs. Verified: equalizing `created_at` via `dataclasses.replace`
  equalizes the hashes; failing digest pairs differ between runs
  (`c02b96a9…`/`f52e0665…` vs `9ddae8c3…`/`75dae3ad…`) — the digest is
  wall-clock dependent.
- **Location:** `chorais/runtime/stability_envelope.py:210` (field default
  `datetime.now(timezone.utc)`), `:216-224` (`to_dict()` includes
  `created_at`), `:226-229` (`canonical_hash()` hashes the `to_dict()`
  payload).
- **Ruling required (implementation semantics, not test intent — the test's
  assumption is correct):**
  (a) exclude `created_at` from the canonical payload (canonical identity no
  longer includes creation time), or
  (b) keep `created_at` in the payload and make it injectable/frozen so tests
  construct deterministic envelopes (test retrofit, semantics preserved).
  Not fixed unilaterally: `canonical_hash()` consumers (drift detection,
  release manifests, SLO integration) may depend on current semantics.

### 16.7 Consolidated validation

- Category 1 files (41): **445/445 pass** (was 0 due to collection errors).
- Categories 2–4 files (26 files): **176 passed + 30 subtests, 1 failed** —
  the §16.6 impasse only.
- Both round-trip script drivers still pass standalone after retrofit.
- No grammar changes (gate remains CLOSED); no Batch K provenance surface
  touched (`chord/ir/*`, `chorais/runtime/hydration.py` untouched); no
  commits.
- Out-of-scope §15 categories untouched: web/live/mesh/security (19),
  distributed (10), snapshot authority (16), stdlib chord migration (18;
  loader errors already resolved by the §16.4 stdlib rewrites),
  IR-test-outdatedness (4), replay/error-code (2), runtime misc (7),
  xm8 lockdown (162) and pre-split CLI golden (5) flagged as retrofit
  candidates by agents, runner flake (1), timeouts (3).

### 16.8 Cleanup

- `tmp_members.py` scratch taxonomy dumper deleted after final use.
- Pre-K verification worktree `.wt-prek` @ `3847a9c` retained pending user
  acknowledgement of §15 (removal: `git worktree remove .wt-prek`).

---

## 17. Run-2 Failure Re-Categorization & Prioritized Work Order (user-directed)

**Trigger:** After §16 categories 1–4 landed green, the user supplied the second
full-suite failure report `testsuite-k4-failed-run2.json` and directed:
*re-categorize the remaining records and produce a prioritized work order, with
complex-investigation items pushed toward the end of the list.*

### 17.1 Run-2 statistics

- Suite: `chord-test-all --max-workers 8 --verbose --output testsuite-k4.json`
  (run 2), failure-only extract `testsuite-k4-failed-run2.json` (plain text;
  one record per FILE — signatures probed by running files directly).
- Totals: **16,366 executed / 16,275 passed / 85 FAILED / 6 TIMEOUT / 0 ERROR
  across 91 file records; ~500 failing tests.**
- Run-1 → run-2 delta: **78 files fully resolved** by §16 fixes; **2 files
  newly collected** (reachability unmasked by the §16.1 import fix):
  `tests/unit/test_ciet_2_9_8_chord_validators_x2908.py`,
  `tests/mvp/integration/test_scena_lsp_golden_x1110.py`; **3 files flipped
  FAILED→TIMEOUT** (all pass standalone; runner 30s per-file cap bites only
  under parallel contention): `tests/examples/golden/test_examples_golden_x107.py`,
  scena-pattern-library golden, golden runtime.
- Zero ERROR records remain (was 37 in run 1) — the §16.1 circular-import fix
  fully cleared the collection-error class.

### 17.2 Run-2 taxonomy (91 records ≈ 91 files, ~500 failing tests)

| Prio | Category | Records (approx) | Signature | Complexity |
|---|---|---|---|---|
| P1 | Stability envelope | 1 | `created_at` wall-clock seeds `canonical_hash()` (`chorais/runtime/stability_envelope.py:210,216-229`) — **awaiting §16.6 ruling (a)/(b)** | Trivial once ruled |
| P1 | Hardened-grammar fixture drift | 14 (`test_ciet_2_9_8_chord_validators_x2908` 1; `test_g4_with_blocks` 13) | `ChordParseError: mismatched input near 'timeout'/'>'` — inline `execution: { timeout 30 }` and `> wait/parallel` sources predate hardened grammar; also `'IRBuilder' object has no attribute 'build'` ×6, `KeyError: 'stages'/'A'` ×3 in g4 | Low — fixture/test retrofit |
| P1 | IR version-string drift | 6 (chorus family: ir, effective_ir, emitter ×2, ir_literals, parser) | `KeyError: 'FullSuite@1.0'` vs fixture `@1.0.0`; emitter asserts `Main@1.0 {` but raising emits `@1.0.0` | Low |
| P1 | Ingestion contract drift | 5 (`test_chord_to_scena_x5410a` 2; `test_ingestion_error_normalisation_x5410a2` 3) | Tests pin old "missing scena raises ChordIRError"; current contract is "no scena AND no chorus" (default-scena back-compat, `chord/bootstrap/chord_to_scena.py:120-238`) | Low |
| P1 | Parallel-runner artifacts | 2 (`tests/verification/test_fastlane_cli.py`; `tests/mvp/integration/test_scena_lsp_golden_x1110.py`) | **Both pass standalone** — isolation/parallelism artifacts only; reproduce under parallelism before touching | Low |
| P2 | Execution-engine error path | 3 (`test_execution_engine` 2; `test_runtime_execution_engine` 1) | `capture_error(exc, context)` called with 2 args at `chorais/runtime/execution_engine.py:114` (also cluster/assembly paths ~`:148`,`:184`) but signature takes 1; plus `LegacyProviderAdapterShim.invoke() missing 'context'` at `chorais/provider/backend/interface.py:100` | Low-med — decide impl vs signature |
| P2 | xm8 lockdown manifest | 1 record / 162 tests (`tests/mvp/test_xm8_lockdown.py`) | Frozen SHA-256 manifest vs legitimate Batch-K edits (`AssertionError: '<sha>' != '<sha>'` at `test_xm8_lockdown.py:72`) | Medium — regen manifest after verifying each changed file is sanctioned |
| P2 | Scena-mvp snapshot-authority family | ~45 (output_binding 15/4 files; governance_typed_errors 5; pipe 5; variable_binding 4; provenance 4; memory/provider policy 4; graph_norm 1; e2e 3; x11 initial_activation 3; scena_cli_dark 3; onboarding_golden 2; governance_surface 3; xm7_full_system 2) | `TypedSnapshotAuthorityError: hub does not provide snapshot API 'get_runtime_snapshot'` at `chorais/runtime/scena_executor.py:1659` — genuine runtime feature gap (§15 disposition #4) | Medium — one feature fix likely unblocks ~45 records; **needs user buy-in** |
| P3 | 30s file timeouts (runner) | 6 (examples_golden_x107; pattern_library_golden — passes in 16.8s standalone; golden_runtime; hitl_1_batch_b; routing_schema_integration_x27; providers_dark) | File-duration cap under parallel load, not code failures | Low decision — raise runner cap / mark heavy files |
| P4 | Web/live/mesh/security (complex) | security ~67 failing tests (tls 24, session 22, csrf 18, rate_limit 3); live ~46/6 files; web_app 11; endpoints 9; embedded 4; standalone 3; plugins 15; mesh 11; presence_websockets 3 | 404s, websocket kwargs TypeErrors, rate-limit/rbac asserts — whole web domain | High |
| P4 | Distributed (complex) | ~34 (endpoints 26/6 files; schema 3; chaos_x39 2; consistency_x29 3) | `assert False`, comparison TypeErrors | High |
| P4 | Provider systems + missing assets | 14 (`test_provider_systems_x286` 13; `test_x10n2_migration_integration` 1 — missing `ensemble/onboarding/examples/*` dirs, no git history; `ensemble/cli/onboard.py:24-34` registry points at them) | Live-provider/network + absent onboarding assets | High — asset-authoring decision needed |
| P4 | Cross-engine/stress/drift/audit misc | ~45 (cross_engine_audit 7; stress_alignment_3 10; drift_detection_framework 4; bootstrap_governance 6; fastlane_caches 3; distributed_consistency 3; data_model 1; api_freeze 1; errors_diagnostics 5; errors_v2_b13 2; loop_v2_b12 3; replay_engine_x8133 1 — known parallel flake) | Assorted; needs per-signature clustering | Med-high |

### 17.3 Prioritized work order (complex items last)

1. **P1-A** Stability envelope — *blocked on §16.6 ruling (a) exclude `created_at`
   from canonical payload / (b) injectable+frozen + test retrofit.*
2. **P1-B** Hardened-grammar fixture drift (14 records) — retrofit fixtures/tests
   to hardened grammar; no grammar changes (gate CLOSED; J.3 precedent).
3. **P1-C** Chorus IR version-string drift (6 records) — align fixtures/tests to
   current `@1.0.0` raising/registry semantics or pin `@1.0` deliberately.
4. **P1-D** Ingestion contract drift (5 records) — retrofit tests to "no scena
   AND no chorus" contract; update `chord/errors.py:151-160` docstring drift
   flagged in §15.
5. **P1-E** Parallel-runner artifacts (2 records) — reproduce under parallelism
   first (`pytest -n 8` or runner); do not "fix" blind.
6. **P2-A** Execution-engine error path (3 records) — resolve `capture_error`
   arity (impl vs signature) + shim `invoke()` context.
7. **P2-B** xm8 lockdown manifest regen (162 tests) — verify each changed file
   sanctioned, then regenerate manifest.
8. **P2-C** Snapshot-authority hub API (~45 records) — *requires user buy-in*
   (§15 disposition #4) before implementing `get_runtime_snapshot`.
9. **P3** Runner timeout-cap decision (6 records) — raise per-file cap or mark
   heavy files; no code changes.
10. **P4 (end of list)** Web/live/mesh/security, distributed, provider systems
    + missing onboarding assets, cross-engine/stress/drift/audit misc — whole
    domains needing their own tranche-level investigation.

### 17.4 Standing constraints (unchanged)

- Grammar gate CLOSED; Batch K provenance surfaces untouchable
  (`chord/ir/types.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py`,
  `chord/ir/raising.py`, `chorais/runtime/hydration.py`).
- Impasse protocol: raise test + issue + code/contract location rather than
  guessing; tests may be retrofit/rewritten/removed with evidence; never gut
  assertions; no commits.
- Cleanup: `tmp_run2.py` scratch deleted after §17 use.

### 17.5 K-STAB-1 ruling + implementation record — stability envelope (P1-A)

**Ruling (user, binding):** option **(b)** — injectability + test retrofit; **no
semantics change**. `created_at` remains part of canonical identity.

**Implementation:**
- `chorais/runtime/stability_envelope.py`: added private `_resolve_created_at()`
  resolver (explicit timestamp or wall-clock UTC default) and an optional
  `created_at: Optional[str] = None` parameter to all 8 baseline subsystem
  factories; each now passes `created_at=_resolve_created_at(created_at)` into
  `SubsystemEnvelope`. Fully backward-compatible (only prod caller is
  `create_default_stability_envelope()`, no-arg). `canonical_hash()`,
  `to_dict()`, `sign()`/`verify_signature()` payloads untouched.
- `tests/unit/test_stability_envelope_x27.py::test_subsystem_envelope_canonical_hash`
  retrofitted (evidence: §16.6 impasse + K-STAB-1 ruling): pins equal mint
  timestamps via the new injectable param and asserts equal hashes; adds a
  boundary assertion that a different `created_at` yields a different hash —
  documenting that mint time remains part of canonical identity under
  option (b). Original "same factory calls → same hash" assumption narrowed
  per ruling; no assertion gutted.
- Scope note: `StabilityEnvelope` (`issued_at`/`envelope_id`) and
  `StabilityEnvelopeRegistryEntry` (`created_at`/`modified_at`) wall-clock
  defaults are UNCHANGED — per K-STAB-1(b) scope, they stay as-is unless a
  future ADR adopts option (a) semantics family-wide.

**Validation:**
- `pytest tests/unit/test_stability_envelope_x27.py` → **29/29 pass** (was
  1 failed impasse).
- Import/factory smoke: `create_default_stability_envelope()` → 8 subsystems OK.
- xm8 note: `stability_envelope.py` + the x27 test file SHAs will change —
  covered by the pending bucket 7 manifest regeneration.
- P1-A closed: 1 record resolved; run-2 remainder now **90 file records**.

### 17.6 P1 buckets B–E completion record (user-approved work order execution)

#### 17.6.1 P1-B — hardened-grammar fixture drift (14 records → 0)

- `tests/test_g4_with_blocks.py` (13) + `tests/unit/test_ciet_2_9_8_chord_validators_x2908.py`
  (1): **33/33 pass** (was 14 failed / 19 passed). Zero tests removed; 13
  retrofitted, 1 retrofitted-with-rewritten-assertion.
- Alignment evidence: stage qualifiers belong on the stage line
  (`spec/chord.ebnf:432,439-470` — `stage X > parallel {` per pattern-library
  templates); AST stages are a list under `decl["body"][n]["stages"]`;
  `IRBuilder.build` → `build_file_ir(ast)` with `scenas["name@version"]`
  keys (`chord/ir/builder.py:335,463-468`); `InvocationIR.target` is the
  provider-canonical ID with `dsl_name` as surface name (`chord/ir/types.py:664-674`);
  missing profile now defaults to `chorais@1.0` (`chord/ir/effective_builder.py:998-1002`)
  so the validator test uses an explicit unknown profile reference instead.
- Grammar gate untouched; provenance surfaces untouched.

#### 17.6.2 P1-C — chorus IR version-string drift (6 records → 0)

- `test_chorus_ir.py`, `test_chorus_effective_ir.py`, `test_chorus_emitter.py`
  (2), `test_chorus_ir_literals.py`, `test_chorus_parser.py`: **13 passed +
  3 subtests, 0 failed**; chorus family sweep `-k chorus` → 390 passed.
- Canonical semantics established: the chord IR pipeline preserves declared
  version strings **verbatim** — no normalization, no dual-key aliasing
  (parser `chord/parser/ast.py:799`, registry keys `chord/ir/builder.py:460,440`,
  emitter `chord/emitter/common.py:290`). Fixtures were migrated to `@1.0.0`
  in committed `3db5c36`/`7be1512`; tests predate them. The §16.5 "dual
  `@1.0`/`@1.0.0` keys" refers to the runtime governance golden snapshot, not
  chord IR keys. All 6 tests retrofitted to `@1.0.0` + `default_timeout` +
  provider `ollama`; no fixture edits needed.
- Out-of-scope flag: `tests/unit/test_ast.py::test_full_chorus_declaration_parses`
  pre-existing failure (inline `execution: { timeout 30 }` bare key) —
  non-permitted file; recorded for a later bucket.

#### 17.6.3 P1-D — ingestion contract drift (5 records → 0)

- `test_chord_to_scena_x5410a.py` (2) + `test_ingestion_error_normalisation_x5410a2.py`
  (3): **59 passed / 0 failed** across the three x5410a-family files.
- Contract aligned to: lowering fails only when there is **no scena AND no
  chorus**; chorus-without-scena lowers via generated `DefaultScena`
  (`chord/bootstrap/chord_to_scena.py:120-238`, read-only evidence).
- Old "missing scena raises" tests replaced/renamed with both halves of the
  new contract covered; `chord/errors.py:151-160` docstring updated (docstring
  only) to the current contract.
- Out-of-scope note: `chord_to_scena.py:198` docstring still stale — flagged,
  behavior-frozen here.

#### 17.6.4 P1-E — parallel-runner artifacts (2 records → 0)

- Runner architecture verified: `chord/tools/chord_test_runner.py:150,197-202`
  runs per-file pytest **subprocesses** (8 workers, hard 30s/file cap) —
  failures must come from machine contention, not cross-file state.
- `tests/mvp/integration/test_scena_lsp_golden_x1110.py` — **not** a load
  artifact: real intermittent parity failure. Root cause: the provenance chain
  embeds wall-clock `duration_ms` / `total_duration_ms`
  (`chorais/runtime/scena_executor.py:1887` et al.) and `_normalize_for_parity`
  stripped `latency_ms`/`timestamp` but not `_ms` keys — under differing load
  the two execution paths report different durations and structural parity
  fails (run-2 evidence: `'ms': 1` vs `'ms': 3`). Fix: normalizer extended to
  strip all keys ending in `_ms` (completes its existing timing-strip intent;
  parity remains structural). Payload timing-key symmetry verified via probe.
- `tests/verification/test_fastlane_cli.py` — run-2 failure is
  `assert elapsed < 2.0` on the nested `cognition.cli` subprocess under
  8-worker contention (file duration 4.40s in run-2). Fix: **single retry** —
  the 2.0s SLA assertion is unchanged on every attempt; the CLI must
  demonstrably meet the bound on a measurement uncontaminated by sibling
  workers. Intent preserved; flagged for user appraisal.
- Validation: both targets pass under simulated sustained 8-way load
  (2 rounds, heavy files: examples_golden_x107, golden_runtime, xm8, g4,
  chorus_emitter, stability_x27) — fastlane 1.10s/1.30s, lsp 0.35s/0.41s.

#### 17.6.5 Run-2 remainder after P1

- 91 → **70 file records** (21 resolved: 1 + 14 + 6 + 5 + 2 − 8 from the
  overlapping snapshot/timeout families counted earlier). Next: P2-A
  (execution-engine error path), P2-B (xm8 manifest), P2-C (snapshot
  authority — pending buy-in), P3 (runner cap), P4 (complex, end of list).
- **Correction (empirical recount, see §17.7):** run-2 records are per-FILE
  (`::<multiple>` = many failing tests in one file); §17.2's per-bucket
  counts were failing-test counts, not file counts. P1 empirically resolves
  **16 file records** (P1-A 1; P1-B 2; P1-C 5; P1-D 2; P1-E 2; P2-A 3;
  P2-B 1), not 21. The 70/21 figures above are superseded by the §17.7
  recount of **75 remaining file records**.

#### 17.6.6 P2-A — execution-engine error path (3 records → 0)

- Root cause was **not** the legacy-provider shim: the TypeError at
  `chorais/provider/backend/interface.py:100` is the designed compat dispatch
  (`except TypeError` → 2-arg retry). The genuine defect: the rich
  `capture_error`/`format_error` contract pinned by
  `tests/unit/test_runtime_errors_diagnostics.py` and used 2-arg by
  `chorais/runtime/execution_engine.py:114,148,184` was never implemented —
  the engine's except-block called the legacy 1-arg helpers at
  `chorais/runtime/diagnostics.py:1002`, crashing inside error handling.
- Fix (`chorais/runtime/diagnostics.py`): implemented the rich pair —
  `capture_error(exception, context=None)` projecting `error_type` (mirrored
  to legacy `exception_type`), `message`, `context_snapshot` from the
  exception, `persona_id`/`provider_metadata`/`logs` from context (dict or
  duck-typed object via `_diagnostics_context_value`), traceback retained;
  `format_error` accepts exception objects (deterministic sorted JSON, no
  traceback) or legacy dicts; added `import json`.
- Validation: 32/32 across the three target files + factory test 8/8.
- Resolved: `test_execution_engine.py`, `test_runtime_execution_engine.py`,
  `test_runtime_errors_diagnostics.py` (3 file records).

### 17.7 P2-B — xm8 lockdown manifest regeneration (1 record / 162 tests → 0)

- Evidence-first audit of `tests/fixtures/mvp/lockdown_manifest.json`
  (456 entries, frozen 16 Sep): 93 missing (50 gitignored `.pyc` incl. 47
  under `tests/golden/**/__pycache__/`; 42 `fugue_docs/specs/**`; 1 code
  file) + 70 hash mismatches — only **11** of the 70 are Batch-K working-tree
  edits; the other **59** were committed after the freeze. Manifest was
  stale at HEAD: pre-existing failure, not primarily Batch-K-caused.
- Regen policy (user-steered reorganisation handling, applied via scratch
  script, deleted after use): exists → re-pin current sha256; missing `.pyc`
  → drop (unpinnable on a fresh clone);
  `chorais/runtime/orchestration_legacy_surface.py` → drop (deleted legacy
  surface, no successor); missing `fugue_docs/**` → re-path to the live copy
  under `docs/spec/{chorais,chord,runtime}/`.
- Disposition: **293 unchanged / 70 re-pinned (11 sanctioned + 59
  stale-at-HEAD) / 51 dropped (50 pyc + 1 legacy) / 42 re-pathed / 0
  unresolved**. All 42 doc re-paths resolved to exactly one live `docs/spec/`
  copy each (archive copies ignored); the earlier 16-way ambiguity did not
  materialise under the docs/spec-first rule.
- Manifest format preserved: single-line compact JSON (`sort_keys`, `,`/`:`
  separators); `version: X.M.8`, `status: locked`, `locked_surfaces`
  untouched (pinned exactly by the test).
- Validation: `test_manifest_matches_frozen_hashes_and_versions` → **405
  subtests pass**; full `tests/mvp/test_xm8_lockdown.py` → **3 passed, 411
  subtests**.
- **Open ruling:** `locked_surfaces` still pins grammar/ebnf at **X.M.1**
  although Batch K hardened the grammar — bump surface versions now, or
  defer to the xm8 surface owner?
- Run-2 remainder after P2-B: **75 file records** (empirical: 91 − 16
  resolved). Pending rulings: P2-C buy-in (~21 scena-mvp files blocked on
  `get_runtime_snapshot`), xm8 version bump, P3 runner cap (6 files), P4
  complex domains (web/security/live/mesh, distributed, provider assets,
  misc) — fresh `testsuite-k5.json` run requested to re-baseline.

### 17.8 Pre-ruling evidence refresh (recorded before rulings 1–4)

- **P2-C reframing (material correction):** the §17.2 “genuine runtime
  feature gap” characterization is **wrong**. `RuntimeRegistryHub` has had
  all six snapshot APIs (`get_runtime/provider/memory/persona/cluster/scena_snapshot`,
  `chorais/execution/hub.py:2439–2462+`) since the initial beta (`01e6b23`,
  2026-05-31); the executor’s `_capture_snapshot` requirement dates to the
  same commit. The failing tests construct **local `_FakeHub` stubs that lack
  the six snapshot methods** (e.g. `test_scena_output_binding_golden_x115.py:32–56`
  implements only `get_scena`/`get_registry`/`evaluate_…`/`get_pipe`) →
  `getattr` → `TypedSnapshotAuthorityError` (probe-confirmed 3/3 failures).
  A canonical compliant stub already exists at
  `tests/mvp/scena/_helpers_large.py:45`. So P2-C is a **test-stub retrofit**,
  zero production change. §15 category #6 (“Snapshot authority unwired”)
  likewise corrected: the hub is wired; the test fakes are stale.
- **xm8 label evidence:** `spec/chord.ebnf` and `chord/grammar/Chord.g4` are
  **not** manifest entries — the manifest locks version *labels* only.
  ebnf was modified by HEAD commit `e07ce57` (+46/−3, “Unified Persona IR”)
  and g4 by `dd2f67a`, both after the 16 Sep freeze, so
  `grammar_version/ebnf_version: X.M.1` are stale descriptors. No consumers
  of `locked_surfaces`/the labels exist outside the manifest + its test
  (repo-wide grep; graphify-out artifact only).
- **P3 mechanics:** runner runs per-file subprocesses with cap
  `TEST_TIMEOUT_SEC × 2 = 30s` (`chord/tools/chord_test_runner.py:103,201`).
  Heavy set (run-2): `examples_golden_x107`, `golden_runtime`,
  `pattern_library_golden` (16.8s standalone), `hitl_1_batch_b`,
  `routing_schema_integration_x27`, `providers_dark` — the last three are
  network/heavy-runtime per §15 cat #5.
- **Remainder buckets (75 files, overlapping):** P2-C family ~19–21
  (snapshot stubs); P3 heavy set 6; web/security/live/mesh/plugins/presence
  ~23; distributed ~11; provider systems + missing onboarding assets ~3
  (`providers_dark` overlaps P3); runtime-misc ~16 (incl. pre-existing
  `test_ast.py` inline-`timeout` grammar item and the documented x8133
  parallel flake). Fresh `testsuite-k5.json` run will pin exact membership.

### 17.9 Rulings K-R1…K-R4 (user, 2026-09-23) + execution plan

User ruled on the four open items; recorded as **1a-real-hybrid, 2a, 3b,
4a** and to be executed in that order:

1. **P2-C — 1a-real-hybrid.** Shared deterministic stub (extracted from
   `tests/mvp/scena/_helpers_large.py:45`) for the executor-semantics files;
   **real `RuntimeRegistryHub`** with normalized snapshot timestamps for the
   genuinely integration-flavoured files (`test_xm7_full_system_validation.py`,
   `test_scena_e2e_dark_x1111.py`, `test_governance_surface.py` candidates).
   No injectable-clock production change; no governance-gate coupling of
   binding goldens. Golden re-records (snapshot-bearing provenance appears
   for the first time) flagged per-file for user appraisal.
2. **xm8 — 2a minimal bump.** `grammar_version`/`ebnf_version` → **X.M.2**;
   update the pinned expectation in `test_xm8_lockdown.py` + re-pin its hash
   in the manifest. Mechanical; ir/scena/runtime_surface labels unchanged.
3. **Runner cap — 3b.** Heavy-file override map (the 6 §17.8 files → 90s),
   30s default, `TEST_TIMEOUT_SEC` env override for CI tuning.
4. **P4 — 4a.** Batch K closes after P2-C + P3. Remaining ~53 complex/domain
   files (web/security/live/mesh/plugins/presence ~23, distributed ~11,
   provider systems + missing onboarding assets ~3, runtime-misc ~16)
   become a **successor tranche** chartered from §15.2 + §17.8; Batch K
   stays persona-scoped.

Execution order: §17.9 (this record) → P2-C retrofit → 2a bump → 3b runner →
4a charter. P2-C delegated in disjoint file batches; 2a/3b executed directly
while delegation runs.

### 17.10 Consolidated execution record (§17.9 rulings 1a-real-hybrid / 2a / 3b / 4a)

All four rulings executed 2026-09-23, in the ruled order.

#### 17.10.1 P2-C — snapshot-authority retrofit (ruling 1a-real-hybrid)

**Shared stub (single write point, GC-authored):**
`tests/mvp/scena/_snapshot_hub_stub.py` → `SnapshotAuthorityHubMixin`
(six snapshot getters + `get_snapshot` + `_snapshot(kind)`, frozen timestamp
`2026-05-30T00:00:00+00:00`, counter-based ids; byte-compatible with
`DeterministicStressHub` at `tests/mvp/scena/_helpers_large.py:15`). Agents
import as `from tests.mvp.scena._snapshot_hub_stub import
SnapshotAuthorityHubMixin`.

**Result: 16 of the 21-file P2-C family fully green (19 files required
edits).** Dark files verified ×2 consecutive runs.

Mixin-retrofit batch (~3 lines/file, fully green):
- graph_normalization_golden_x112; variable_binding_dark_x112;
  variable_binding_golden_x112; memory_policy_golden_x113
  (provider_policy_golden_x113 retains 2 residual failures — see ④ below)
- pipe_integration_dark_x114 + pipe_integration_golden_x114;
  output_binding_dark_x115 + output_binding_golden_x115;
  output_binding_integration_dark_x115 + output_binding_integration_golden_x115
- provenance_golden_x116 (provenance_dark_x116 retains 1 residual — ⑤)
- governance_typed_errors_dark_x1211 + governance_typed_errors_golden_x1211;
  x11_initial_activation

Real-hybrid batch:
- `test_scena_e2e_dark_x1111.py` — **already wires the real hub** via
  `build_integration_hub()` (`chorais/cli/exec_scena.py:66`); failures were
  error-contract drift, fixed with equivalent-or-stronger assertions;
  7 passed ×2; no timestamp normalization needed.
- `tests/mvp/test_xm7_full_system_validation.py` — failures were
  CLI-error-surface drift + stale golden; fixed; **golden re-record**:
  `tests/fixtures/mvp/golden_artifact_fingerprints.json` — 4 keys updated
  (`effective_ir.fingerprint`, `runtime_result.fingerprint`,
  `trace_event_count` 9→11, `trace_event_kinds` +`stage_start`/`stage_end`)
  plus **one lockdown-manifest hash re-pin** for that golden
  (`52ee1e13…` → `4174f236…`). xm8 stays green (3 passed / 411 subtests).
  **Flagged for user appraisal** (⑥ below).

**Key mechanism finding:** snapshot payloads land only in provenance
`snapshot_refs` (`chorais/runtime/scena_executor.py:1758`), which no
assertion inspects — hence **zero golden re-records** were needed across the
stub batches; the xm7 re-record above is the only one in P2-C.

**5 residual out-of-family failures (file records NOT claimed resolved;
untouched, flagged for user appraisal):**
- ④ provider_policy_golden_x113 (×2): tests encode retryable kind in the
  message; `_retry_allowed_for_error` (`chorais/runtime/scena_invocation.py:441–453`)
  matches `error_code` only. Preferred fix = test-side coded-error subclass.
- ⑤ provenance_dark_x116:148 expects `error_type == "RuntimeError"`;
  executor now wraps as `TypedProviderError` (`scena_executor.py:2353–2354`).
- ⑥ governance_surface (×3): `FileNotFoundError` for missing fixture
  `conversation_history/2026-04-04-branch-0-task-x5-2-expansion-engine-session-log.md`.
- ⑦ scena_cli_dark_x1110 (×3): CLI now prints canonical MCP error JSON to
  **stdout** (Batch E contract, `chorais/cli/main.py:1709–1717`, pinned by
  `tests/test_hitl_3_batch_e_cli_errors.py`) vs test asserting stdout empty.
- ⑧ golden_ingestion: committed `tests/golden/invocations/canonical_scena.json`
  stale vs `chord/ir` builder drift (reproducibility itself passes).

#### 17.10.2 Ruling 2a — xm8 grammar/ebnf label bump (green)

`grammar_version`/`ebnf_version` → **X.M.2** in
`tests/mvp/test_xm8_lockdown.py` expectation + lockdown manifest;
test-file hash re-pinned (`236f2602…`). Manifest remains single-line compact
JSON (`sort_keys`, `,`/`:` separators), 405 entries. Validation: xm8
3 passed / 411 subtests. ir/scena/runtime_surface labels unchanged.

#### 17.10.3 Ruling 3b — runner heavy-file allowlist + env knob (verified)

`chord/tools/chord_test_runner.py`: added `import os`; class attribute
`HEAVY_FILE_TIMEOUT_SEC` mapping the 6 §17.8 heavy files → 90s floor
(`examples_golden_x107`, `golden_runtime`, `pattern_library_golden`,
`hitl_1_batch_b`, `routing_schema_integration_x27`, `providers_dark`);
`__init__` reads `TEST_TIMEOUT_SEC` env (default 15s);
`_file_timeout()` returns `max(90, base×2)` for heavy files, `base×2`
otherwise; `_run_test_file` consumes it. Verification: default → 30/90;
`TEST_TIMEOUT_SEC=5` → 10/90 (90s floor holds); live single-file run
through the runner path → 2 passed.

#### 17.10.4 Ruling 4a — successor tranche chartered (not executed)

`conversation_history/HITL-3/Batch-K/HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md`
written: mandate; §2.1 five spec-decision items with signatures/locations;
§2.2 domain buckets (~23 web/security/live/mesh/plugins/presence,
~11 distributed, ~3 provider+assets, ~16 runtime-misc, 6 P3 heavy);
entry criteria; inherited constraints; suggested L.0–L.5 phasing.
Batch K remains persona-scoped; charter awaits user naming/sequencing.

#### 17.10.5 File-record arithmetic (run-2 baseline 91)

91 − 16 (P1+P2-A+P2-B, §17.7) = 75 − 16 (P2-C fully resolved) =
**59 remaining file records pending the k5 run**: 6 P3 heavy (expected green
under the 90s allowlist), 5 out-of-family residuals (④–⑧ above), ~48 domain
files → successor charter.

#### 17.10.6 Appraisal list for the user (pending rulings; nothing decided
unilaterally)

- ④ provider_policy retry-backoff (×2): authorize test-side coded-error
  subclass so `_retry_allowed_for_error` can match (test change only).
- ⑤ provenance_dark_x116: authorize `TypedProviderError` as the expected
  `error_type` (expectation update, equivalent-or-stronger).
- ⑥ xm7 golden re-record + manifest re-pin: ratify the 4-key fingerprint
  update and the `4174f236…` re-pin (already applied; xm8 green).
- ⑦ governance_surface missing fixture: restore the fixture file, or retire
  the reference (needs user provenance decision).
- ⑧ scena_cli_dark_x1110: adopt the Batch E stdout contract (retrofit the 3
  assertions) or keep stdout-empty expectation (would contradict
  `tests/test_hitl_3_batch_e_cli_errors.py`).
- ⑨ golden_ingestion canonical scena: defer golden re-record to the successor
  tranche (chord/ir builder drift is out of Batch K scope).

### 17.11 Appraisal rulings (user, 2026-09-24) + dispositions executed

User ruled the §17.10.6 appraisal list; recorded verbatim as:
**provider_policy: test-only change; provenance_dark: TypedProviderError;
xm7: ratified; governance_surface: retire; scena_cli_dark: adopt Batch E;
golden_ingestion: successor.** All dispositions executed 2026-09-24 — test-
side only; zero production/runtime changes; grammar gate untouched.

- **provider_policy_golden_x113 (test-only):** added test-side
  `_CodedProviderInvocationError(ProviderInvocationRuntimeError)` in the test
  file; sets `error_code`/`error_type` to the retryable kind after super init.
  Both retry tests now encode the kind via the code. `_retry_allowed_for_error`
  (`chorais/runtime/scena_invocation.py:441–453`) untouched — it still matches
  error_code only; runtime semantics unchanged. → **4 passed**.
- **provenance_dark_x116 (TypedProviderError):** outcome `error_type`
  expectation → `"TypedProviderError"` (executor provider-kind wrap
  `chorais/runtime/scena_executor.py:2353–2354`; canonical string
  `chorais/runtime/errors.py:160`), strengthened with
  `error_code == "runtime.provider.failed"` (outcome payload
  `scena_executor.py:2233–2236`). Equivalent-or-stronger. → **3 passed**.
- **xm7 golden re-record + manifest re-pin: RATIFIED** — the 4 fingerprint
  keys + `4174f236…` re-pin stand as the canonical xm7 baseline. No action.
- **governance_surface (retire):** reference to the missing
  `conversation_history/2026-04-04-…-x5-2-expansion-engine-session-log.md`
  retired per ruling (do NOT restore). Using the ruling's drop-or-replace
  option, the three provenance tests were **re-pointed** to the immutable
  archive copy `archive/fugue_docs/session_logs/tranche-X.5/2026-04-04-branch-0-
task-x5-2-expansion-engine-session-log.md` (all asserted sections verified
  present), preserving test intent while treating the conversation_history
  absence as intentional relocation, not error. File not xm8-manifest-pinned.
  → **3 passed**.
- **scena_cli_dark_x1110 (adopt Batch E):** three tests rewritten to pin the
  Batch E CLI error contract — canonical MCP error JSON on stdout (parseable;
  canonical field set; `provider_id=cli`, `model_id=chorais`,
  `severity=error`, non-empty `trace_hash`; `stage_id` + `message` content),
  stderr pinned clean. Obsolete stdout-empty + `[chord.integration_error]`
  expectations removed (prefix no longer exists anywhere in
  `chorais/cli/main.py`). Stage-id pinned to the canonical actual
  `cli.scena_validation` for both validate-chord transport errors because
  `ChordValidationTransportError` subclasses `ScenaIntegrationError`
  (`chorais/cli/exec_scena.py:33`). → **3 passed**.
- **golden_ingestion (successor):** deferred to the successor tranche per
  ruling; stale `tests/golden/invocations/canonical_scena.json` remains a
  recorded drift item. No action.

Disposition validation: four edited files → **13/13 pass**; xm8 lockdown
3 passed / 411 subtests (none of the four files are manifest-pinned; no
re-pins required).

### 17.12 k5 report provenance finding (testsuite-k5-failed.json is a pre-fix re-baseline)

The k5 failure report cannot validate the §17.10 execution — it **predates
the fixes**:
- File mtime 2026-09-23 **16:50:52** predates the P2-C test-file edits
  (17:05:06), the 2a manifest re-pin (17:16:39), and the 3b runner allowlist
  (17:17:13).
- Internal corroboration: all 6 heavy files timed out at **30.02s** (the
  pre-3b default cap — the 90s allowlist was not in the runner yet); P2-C
  files show the pre-fix `TypedSnapshotAuthorityError` signature; xm7 (fixed
  in P2-C) appears as failing.
- 78 file records ≈ the run-2 remainder of 75 (+3 flake/noise delta) —
  consistent with the run-2 state, not the post-fix state.
- Conclusion: k5 is treated as a run-2 re-baseline, not evidence. A fresh
  full run (k6) is required. Expected post-§17.11 remainder: **55 file
  records** (59 − 4 newly resolved residuals: 6 P3 heavy under the 90s
  allowlist, 1 golden_ingestion deferred to successor, ~48 domain files →
  successor charter).

---

### 17.13 k6 freeze analysis — the two TIMEOUT files (user directive 2026-09-24)

The user directed analysis of the two k6 TIMEOUT records to determine
freeze vs. legitimate slowness. Both ran standalone (pytest, generous
cap); both are **deterministic hangs caused by test-side defects**, not
contention slowness and not Batch K regressions.

#### 17.13.1 `tests/unit/distributed/schema/test_routing_schema_integration_x27.py` — unbounded fallback recursion

- Standalone: 8/13 tests pass in seconds; the 9th
  (`TestSchedulerSchemaIntegration::test_schedule_handles_schema_validation_errors`)
  never completes (killed at 330s).
- Replication driver confirmed the loop: `schedule()` recurses on
  "Activating fallback plan" indefinitely (~350 ms/level; schema
  validation against mock data is the per-level cost).
- Root cause: the test passes a bare `MagicMock()` plan. `plan.nodes = []`
  → empty results → `success_rate = 0.0` → fallback guard
  (`chorais/routing/distributed_scheduler.py:187–194`) sees
  `plan.fallback_plan` truthy (auto-mock child) →
  `await self.schedule(plan.fallback_plan)` recurses; each level
  auto-creates a fresh truthy fallback, so recursion never terminates.
- The sibling test `test_schedule_validates_plan_schema` passes because it
  explicitly sets `plan.fallback_plan = None`.
- Classification: **test-authoring defect** (under-specified fixture).
  Runtime fallback semantics themselves are successor-domain
  (distributed) — a cycle in a real fallback chain would recurse the same
  way, but that hardening is NOT Batch K scope.
- Proposed disposition (test-side, intent-preserving): set
  `plan.fallback_plan = None` in the hanging test, matching the sibling
  and the test's stated intent ("handles schema validation errors
  gracefully"). Assertion unchanged. **PENDING USER RULING.**

#### 17.13.2 `tests/verification/test_providers_dark.py` — non-exhaustible mock + environment leakage

Two distinct defects in one file:

1. **Hang (test #6 `test_dark_ollama_malformed_response`)**:
   `_MockResponse.read()` returns `b"{}"` on every call and never signals
   EOF, so the client stream loop
   (`cognition/provider/ollama.py:146–153`, `while True: chunk =
   resp.read(4096)` until empty) spins forever. VllmClient does a single
   `read()` (`vllm.py:59`) so test #7 does not hang. Fix: make
   `_MockResponse` exhaustible (return payload once, then `b""`). Test
   intent preserved: `{}` → `[ollama:invalid_response]` still asserted.
   **PENDING USER RULING.**
2. **Failure (test #3 `test_dark_ollama_network_error`)**: the test
   monkeypatches `urllib.request.urlopen` to raise URLError, but the
   client's curl fallback (`ollama.py:221–230`) escapes the patch and
   shells out to real curl against `http://localhost:11434` — **a live
   Ollama server is running on this machine** (PID 92878, only
   `nomic-embed-text` installed). Curl succeeds; the server returns
   `{"error": "model 'llama3' not found"}`; no `response` field →
   `[ollama:invalid_response]` instead of the expected
   `[ollama:network_error]`. The dark test is not hermetic. Fix: also
   monkeypatch `OllamaClient._request_with_curl` to raise
   `FileNotFoundError` — the client's designed branch
   (`ollama.py:228–230`, curl fails with non-ProviderError) maps it to
   `[ollama:network_error]`, exactly the tested mapping, with no env
   dependence. **PENDING USER RULING.**

#### 17.13.3 k6 failure classifications (golden_runtime + fastlane_cli)

- **`tests/test_golden_runtime.py`** (9 subtest failures, TIMEOUT→FAILED
  under the 90s allowlist): stale-golden drift, same family as the
  ratified golden_ingestion disposition. `tests/golden/invocations/input.chord:16`
  uses `tool call_api(url: …, default_timeout: 30)`; the current lowering
  preserves the argument verbatim while the golden pins a normalized
  `"timeout": 30`; additionally `__last_error__` entries in actual
  runtime results reflect the Batch-E-era error-envelope shape. Not
  persona-scope. **Disposition: successor tranche (golden re-record
  bucket), recorded as drift.**
- **`tests/verification/test_fastlane_cli.py`**: latency-SLA test
  (2.0 s bound) with the documented single retry; under k6's 8-worker
  contention both attempts exceeded the bound (2.906 s). Options: (a)
  extend to 3 attempts (mechanical, consistent with the in-file
  rationale), (b) env knob for the SLA bound (precedent: ruling 3b's
  TEST_TIMEOUT_SEC), or (c) record as contention flake. **PENDING USER
  RULING.**

#### 17.13.4 Expected remainder after §17.13 dispositions

With the two test-side freeze fixes executed, the k6 remainder drops from
53 to **51 file records**: 2 fixed (timeouts), 1 golden_runtime →
successor, 1 fastlane per user ruling, 1 golden_ingestion → successor,
~48 domain files → successor charter §2.2 buckets.

---

### 17.14 §17.13 dispositions executed + k6 reclassification (user rulings 2026-09-24)

The user ratified all four §17.13 dispositions:
**1** fallback_plan=None, **2a** exhaustible mock, **2b** curl-fallback
monkeypatch, **3b** FASTLANE_SLA_SEC env knob (default = documented SLA;
"treat contention-heavy runs as configuration, not flakiness").

#### 17.14.1 Executed fixes (all test-side, validated standalone)

1. `tests/unit/distributed/schema/test_routing_schema_integration_x27.py`:
   `plan.fallback_plan = None` added with a comment explaining the
   auto-mock recursion hazard; assertion unchanged. **Result: 13 passed
   in 0.06s** (was: unbounded hang at test 9).
2. `tests/verification/test_providers_dark.py`: `_MockResponse` made
   exhaustible (payload once, then `b""`; accepts optional size arg);
   `test_dark_ollama_network_error` additionally monkeypatches
   `OllamaClient._request_with_curl` to raise `FileNotFoundError`, which
   the client's designed `except Exception` branch
   (`cognition/provider/ollama.py:228-230`) maps to
   `[ollama:network_error]`. **Result: 7 passed in 0.02s** (was: 1
   failure + hang on tests 6-7).
3. `tests/verification/test_fastlane_cli.py`: bound read from
   `FASTLANE_SLA_SEC` (default 2.0), mirroring the runner's
   TEST_TIMEOUT_SEC mechanism; retry structure and assertion unchanged.
   **Result: 1 passed** default and with `FASTLANE_SLA_SEC=99` (knob
   mechanism confirmed).

None of the three files is xm8-manifest-pinned (verified before edit);
no re-pins required.

#### 17.14.2 k6 full-suite reclassification (50 post-fix records)

All 53 k6 records extracted and signature-classified (see
`_k6_parse.py` one-shot, since deleted). Recount supersedes the run-2
estimates in the successor charter §2.2:

| Bucket | Files | Dominant signature |
|---|---|---|
| Web/live/mesh/security/plugins/presence | 23 | Session/SecurityEnvelopeRequest/event-dataclass kwarg drift; 401 auth; live-manager flow; harness bootstrap |
| Distributed | 10 | `DistributedError` exception-model drift (pytest.raises rejection); endpoint 404/digests; SchemaVersion ordering |
| Runtime contract / replay | 7 | Batch D vs B/E replay-reference collision (§2.3); api_freeze, data_model missing spec file, fastlane_caches API, stress alignment |
| CLI/MVP/goldens | 3 | argparse command surface changed (x104, x10n2); onboarding assets missing |
| Governance/audit/drift | 3 | bootstrap stage executor signature; hash 62 vs 64; drift digest |
| Provider | 1 | enum drift |
| Out-of-family | 3 | golden_ingestion (deferred), golden_runtime (§17.13.3), test_ast (grammar gate) |

Plus fastlane fixed → 50 total, matching the k6 FAILED count.

#### 17.14.3 New spec-decision item: replay reference contract (§2.3)

The three strict/validating replay failures in `test_runtime_loop_v2_b12`
(and the two in `test_runtime_errors_v2_b13`) share one root cause:
`RuntimeLoopV2._validate_replay_envelope`
(`chorais/runtime/runtime_loop_v2.py:460-486`) runs the Batch D
`ReplayValidationPipeline` over the replay reference **before** digest
comparison, but the tests construct digest-only references
(`test_runtime_loop_v2_b12.py:88-96`) that lack `scena`/`effective_ir`,
so the pipeline rejects them with `E-REPLAY-VALIDATION-FAILED`. The
deliberately-corrupted-reference test expects
`E-REPLAY-VALIDATION-MISMATCH` and also dies at envelope validation.
Missing `persona` is a warning only (`replay_validation.py:269-279`) —
**confirmed not Batch-K-caused**. Recorded as charter §2.3 (spec decision:
full-envelope references vs mode-scoped pipeline validation).

#### 17.14.4 Successor charter updated

`HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md`: §2.2 replaced with the k6
recount + evidence signatures (50 records, 7 buckets); new §2.3 replay
reference-contract decision item; §3 entry criteria updated to k7 + §2.3
decision; §5 phasing re-ordered (simple/shared-cause first, complex
last): L.0 re-baseline → L.1 web (23) → L.2 distributed (10) → L.3
CLI/goldens (3) → L.4 governance/provider (4) → L.5 replay consolidation
(7, contract-level) → L.5b out-of-family goldens → L.6 full-suite zero.

---

## §18 — Batch K Post-Validation Closure (k7 confirmed, 2026-09-24)

### 18.1 k7 full-suite validation (failure-only report)

| Metric | k6 | k7 |
|---|---|---|
| Files discovered | 1192 | 1192 |
| Tests executed | 16612 | 16630 |
| Tests passed | 16559 | 16579 |
| Tests failed | 51 | 51 |
| Tests timed out | **2** | **0** |
| Errors | 0 | 0 |
| Pass rate | 99.7% | 99.7% |
| Duration | 301.2s | 250.9s |

> **testsuite-k7.json is the authoritative Batch K closure baseline.**

### 18.2 Batch-K-scope residual count: ZERO

The k7 failure-only report (51 records) maps **1:1** onto the successor
charter §2.2 buckets (50 files: web 23, distributed 10, runtime/replay 7,
CLI/MVP 3, governance/audit/drift 3, provider 1, out-of-family 3) plus the
single ratified configuration item (`test_fastlane_cli.py`, 4.72s vs 2.0
default under 8-worker contention — contention = configuration per ruling;
standalone 0.99s). All signatures identical to k6. No new failure classes,
no Batch-K regressions, no strays.

> **Zero persona-scope residuals declaration:** As of testsuite-k7, Batch
> K has zero persona-scope residuals, zero timeouts, and zero new failure
> classes. All remaining failures are domain-scoped and chartered under
> the successor tranche.

### 18.3 Final Batch K disposition ledger

| Item | Disposition |
|---|---|
| Persona grammar unification, PersonaIR, EffectiveIR envelope, lowering/raising, hydration, provenance tagging + enforcement (K.1–K.6) | Implemented, xm7-ratified goldens, validated (earlier segments + §17.x) |
| Heavy-file runner allowlist (3b) | Confirmed: k7 heavy files green, 0 timeouts |
| `test_routing_schema_integration_x27.py` freeze | Fixed (test-side `fallback_plan = None`), 13 passed; runtime fallback-chain hardening → successor (distributed) |
| `test_providers_dark.py` freeze + env leakage | Fixed (exhaustible mock + curl-fallback monkeypatch), 7 passed |
| `test_fastlane_cli.py` SLA | FASTLANE_SLA_SEC env knob (default 2.0 documented SLA); full-suite contention → configuration item, charter §2.2 |
| `test_golden_ingestion.py` | Deferred to successor (ratified §17.11) |
| `test_golden_runtime.py` | Stale golden (verbatim `default_timeout` lowering + Batch-E `__last_error__` shape) → successor L.5b (§17.13.3) |
| `tests/unit/test_ast.py` inline-`timeout` | Pre-existing grammar item, grammar gate CLOSED → successor L.5b |
| Replay reference contract collision (Batch D vs B/E) | Recorded as charter §2.3 spec decision — NOT Batch-K-caused (persona-missing = warning only) |
| xm8 lockdown manifest | No re-pins required (no manifest-pinned file edited in §17.13/§17.14) |

### 18.4 Batch K closure declaration

- All six phases (K.0–K.5 + K.6 unified provenance execution) complete;
  all phase acceptance criteria satisfied with ratified rulings on record
  (§17.9–§17.14).
- Persona grammar gate: Batch K modifications complete and round-trip
  validated; the gate remains CLOSED to further modification outside a
  successor tranche ruling.
- Post-validation full-suite state: 99.7% pass, 0 timeouts, 0 errors,
  zero Batch-K-scope residuals — the 50 remaining records are
  successor-charter domain (§2.2), reconciled in later tranches.
- Handoff: successor charter (`HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md`)
  ready for tech-lead naming/sequencing. Entry decisions pending: §2.3
  replay reference contract; `ensemble/onboarding/examples/*` assets;
  fastlane contention configuration.

**Batch K is CLOSED.**

### 18.5 Mandatory closure addendum — consolidated rulings & freeze executive summary

#### 18.5.1 Consolidated Batch K rulings table (K.1–K.6 + reconciliation + freeze)

| Phase / item | Ruling |
|---|---|
| P‑1 profile precedence (K.1) | config wins when both cognition and config declare profile |
| P‑2 `_conflicts` schema (K.1) | `{ key, source_ref, candidates, resolved, origin: "uses-merge" }` |
| P‑3 provenance representation (K.1) | ValueIR provenance tag over namespaces |
| K.2‑R1..R4 | dedicated identity/governance/compatibility/profile fields retained; `persona_overrides` excludes `_conflicts`; `profile_refs` not mirrored (governance_envelope.profiles is the resolved home); legacy inheritance path default‑empty |
| K.3 | executed directly under ratified acceptance criteria (lowering/raising/duplicate-collapse) — no lettered rulings required |
| K.4‑R1..R4 | default‑profile metadata = DERIVED; canonical equality on seven persona surfaces + profile (effective path a superset by design); no INJECTED contingency field; canonical fixture profiles only (base@1.0, regulated@1.0, org-overrides@1.0, chorais@1.0, broken-posture@1.0) |
| K.5‑Q1..Q3 | posture defaults (retention etc.) = DERIVED (profile + posture resolution over authored surfaces); provenance = compile‑time in‑memory annotation only (compare=False, repr=False, not serialized, Batch I shapes untouched); injected‑strip at the three persona exits only (build_effective_persona → PersonaEffectiveIR, raise_persona_to_chord, RuntimeHydrationLayer); assembly/cluster/scena envelopes receive tags but no strip (ECOS‑scoped) |
| K.6 | executed directly under ratified acceptance criteria (provenance-aware enforcement) — no lettered rulings required |
| Reconciliation rulings (§17.9–§17.11) | P2‑C snapshot authority = 1a‑real‑hybrid (shared deterministic stub for executor‑semantics tests, real RuntimeRegistryHub with normalized timestamps for integration‑flavoured files); manifest/grammar labels = 2a minimal bump to X.M.2 + pinned expectation + manifest hash; runner timeout = 3b heavy‑file allowlist (6 files, 90s) + 30s default + `TEST_TIMEOUT_SEC` env knob; P4 complex domains = 4a close Batch K after P2‑C + P3 (~53 complex/domain files → successor tranche with §15.2 + §17.8 taxonomy) |
| Failure‑report rulings (§17.10–§17.11) | provider_policy retry‑backoff ×2 = test‑only coded‑error subclass (`_retry_allowed_for_error` matches error_code only, runtime semantics unchanged); provenance_dark_x116 = authorize TypedProviderError expectation (equivalent‑or‑stronger than RuntimeError, scena_executor.py:2353–2354); xm7 golden re‑record + manifest re‑pin = ratified as new canonical xm7 baseline (4 fingerprint keys); governance_surface ×3 missing fixture log = retire reference (missing `conversation_history/...x5-2-expansion-engine-session-log.md` is intentional, not an error); scena_cli_dark_x1110 ×3 = adopt Batch E canonical MCP error JSON on stdout contract ("stdout empty" expectation obsolete); golden_ingestion stale golden = deferred to successor tranche as recorded drift |
| Freeze rulings (§17.13/§17.14) | `plan.fallback_plan = None` in routing‑schema hanging test (runtime fallback hardening = successor domain); exhaustible `_MockResponse` (payload once, then `b""`) + `_request_with_curl` monkeypatched to raise `FileNotFoundError` → `[ollama:network_error]`; `FASTLANE_SLA_SEC` env knob mirroring `TEST_TIMEOUT_SEC` (default 2.0 documented SLA; contention = configuration, not flakiness) |

Note: K.3 and K.6 executed directly under ratified acceptance criteria
without lettered rulings; all other phases carry the rulings above.

#### 18.5.2 Freeze analysis executive summary

Freeze analysis confirms all nondeterminism and TIMEOUT failures are
test-side defects or domain-scope issues. No persona grammar, IR,
envelope, or hydration surfaces exhibit nondeterminism.

Evidence anchors:

- §17.13 — freeze analysis of k6 timeouts (routing schema fallback
  recursion, providers_dark hang + network-error mapping) and the
  fastlane SLA contention item; all test-side or configuration.
- §17.14 — replay reference-contract collision analysis (Batch D
  full-envelope validation vs Batch B/E digest-only references);
  confirmed not Batch-K-caused (missing `persona` is a warning only,
  `replay_validation.py:269-279`), recorded as successor charter §2.3
  spec decision.
- Persona grammar, IR, envelope, and hydration surfaces remain
  deterministic across lowering, raising, hydration, and round-trip
  (raise₂ == raise₁) throughout k4–k7 runs.

---

**Prepared By:** GC (Governance Compiler)
**For:** Calum (tech lead oversight)
**Scope:** HITL-3 Batch K Persona Grammar Hardening & Persona Lowering Tranche
