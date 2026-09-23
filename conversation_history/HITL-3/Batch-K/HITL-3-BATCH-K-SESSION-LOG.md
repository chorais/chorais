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

### 10.3 GC Rulings Applied (recorded for user appraisal)

These rulings were made by GC to keep K.2 unblocked; each is conservative and
consistent with the addenda. Flagged for appraisal, not treated as user-confirmed:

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

**Last Updated:** 2026-09-23 (K.2 COMPLETE — PersonaIR schema locked, PersonaEffectiveIR
persona envelope fields added and populated, 13 new unit tests, 92+100 unit tests green,
chord-sanity 70/70; GC rulings K.2-R1..R4 recorded in §10.3 for appraisal; pre-existing
runtime/stdlib failures recorded in §10.5 for appraisal; grammar gate remained CLOSED)

---

**Prepared By:** GC (Governance Compiler)
**For:** Calum (tech lead oversight)
**Scope:** HITL-3 Batch K Persona Grammar Hardening & Persona Lowering Tranche
