# CHORD-IR-AND-CAPABILITY-MANIFEST-CONTRACT-PROPOSAL-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D3)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Illustrative contract proposal for Authority ratification — **NOT RATIFIED, NOT IMPLEMENTED**
Baseline: HEAD `38945003`; no tracked-source change made by this document
Date: 2026-12-22

**Status preamble.** Every schema in this document is *illustrative* — a drafting target for a future ratified contract, not a production schema change and not a claim that any structure below exists in the tree today. Where a section cites as-built code, the citation describes current behaviour that the proposal would *replace or extend*; where it cites the transcript, the citation is a *design proposal* recorded there, never current grammar. This document does not modify `chord/`, `chorais/`, grammar, parser pins, XM8, M7 or FCQR records.

---

## 1. Typed expression IR (replacing string-carried predicates)

### 1.1 As-built problem

- The current evaluator has **no arithmetic**: `chord/grammar/Chord.g4:1045` and `chord/parser/ast.py:2481` record the deliberate absence. Typed scalar expressions (WS6-D D2) are comparisons and boolean logic only.
- Predicate carriage is **stringly typed**: predicates are carried as source strings rather than a structured expression tree (reported in the post-MVP assessment D1; to be revalidated at Phase 2 entry per D5 §2). This is the single structural caveat recorded against AD-06 ("Compatible — LARGELY") in the assessment report §11.
- Consequence: any second backend would have to **re-parse Chord predicate strings** — defeating the point of a backend-independent IR and making cross-backend conformance untestable at the expression level.

### 1.2 Proposed structure (illustrative)

A typed, closed, versioned expression IR — `ExpressionIR` — produced by the parser/AST pass and consumed by every backend:

```jsonc
// ILLUSTRATIVE ONLY — no schema change is proposed or made by this document
{
  "expression_ir_version": "E.1",
  "kind": "comparison",
  "op": "lte",
  "left":  { "kind": "reference", "path": ["attempt", "count"] },
  "right": { "kind": "integer_literal", "value": 3 }
}
```

Design constraints (all derive from existing contracts):

1. **Closed node set.** Literal (integer/number/boolean/string), reference, comparison, boolean connective, collection constructor (expression-position only — see §1.3), function call. Anything else is a parse-time rejection, preserving the fail-closed loudness contract.
2. **Arithmetic is a ratification question, not an IR question.** The IR itself would carry `arithmetic` nodes from version E.1, but the *parser* only emits them once the Authority ratifies arithmetic into the grammar (D5 Phase 1). An unused node class is cheaper than a structural migration later; an unratified operator set is never emitted.
3. **Every node carries provenance** (source span, defining stage/scope) matching the existing provenance contracts (WS-7 M5) so attribution survives lowering.
4. **`PredicateIR.expression` retention window.** The string field remains populated during a compatibility window; typed carriage becomes authoritative only after a frozen serialisation acceptance (§9). Removal is a separate authority act.

### 1.3 Scope discipline

This proposal covers **expression-position** typing only. Statement-level semantics (`let`, `define`, `for each`, `with`, `on_error`) remain governed by the accepted WS-LE contracts (LE-M1..M4) and are not restructured here. The IR is a *carriage* layer beneath them, not a competing semantics.

### 1.4 Two-stage carriage plan (AR-01 refinement, 2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01)

The original roadmap placed the authoritative ExpressionIR freeze wholly in Phase 2 (F-1), after a Phase 1 computational core that itself needs arithmetic, calls and typed collections — risking expansion of Python-specific string carriage followed by immediate migration. The refined plan separates ExpressionIR into two distinct stages with two distinct gates:

| Stage | Gate | Content |
|---|---|---|
| **Stage 1 — Phase 1 minimum carriage (P1-M0)** | *Phase 1 minimum expression-carriage design and acceptance*, BEFORE any new expression form is emitted into grammar/IR | Minimal typed expression node contract for the new computation space: typed literals, references, arithmetic, comparisons, boolean operations, expression-position collections, and future function-call nodes. The parser emits nothing unsupported. `PredicateIR.expression` string carriage retained with explicitly tested parity. No second evaluator, no independent parser |
| **Stage 2 — Phase 2 authority freeze (F-1)** | *Phase 2 canonical freeze* | Byte-stable serialisation, stable identity, schema versioning, cross-backend conformance vectors, and eventual compatibility-field retirement by separate authority act |

The two gates are **not the same gate**: the initial node contract is not cross-runtime portability certification, and Stage 1 acceptance must never be cited as the freeze. Stage 1 is released only with an independently commissioned arithmetic slice — never by this document. D5 Revision 01 carries the roadmap placement (P1-M0 before/alongside P1-M1).

---

## 2. Canonical Scena as compilation authority (AD-06 conditions)

### 2.1 As-built basis

`chorais/scena/canonical.py:54-93` already materialises Canonical Scena as `__ir_type`-tagged JSON — a typed, self-describing, persisted form. The post-MVP assessment (AD-06) identified this as the natural **backend-independent compilation authority**; the transcript independently converges: "the compiler's output — canonical IR — is the portability contract" (L2159-2165, Option E supported by the canonical-IR pipeline) and "I would not assume the existing Chord IR is ready" (L2196).

### 2.2 Conditions AD-06 attaches (made explicit here)

Canonical Scena becomes the *compilation authority* only when both are frozen and accepted:

| Condition | Content | Where drafted |
|---|---|---|
| C-1 | **Frozen serialisation semantics** — byte-stable, versioned, golden-vector-tested representation of every accepted IR type (including ExpressionIR from §1) | §9 this document |
| C-2 | **Frozen identity semantics** — stable module/function/scena identity scheme that survives file reorganisation, backend change and cross-runtime carriage | §3 this document |

Until both conditions are ratified, Canonical Scena remains what it is today: the execution materialisation inside the Chorais runtime — not a cross-backend interchange contract.

### 2.3 What this does NOT do

- It does not make the persisted Scena a **checkpoint** format. Checkpoint/resume remains Pause #12-prohibited; the durability boundary model (D4) treats restart evidence as journal records, not serialised execution state.
- It does not claim cross-runtime replay. Replay is runtime-hosted evidence replay (WS-7 M6); cross-runtime deterministic replay is explicitly a separate, harder guarantee (assessment report D6; commission §3.6; transcript L3892-3927).

---

## 3. Module and function stable identity

### 3.1 Problem

Today imports are persona-composition (`chord/parser/ast.py:1309`, `Chord.g4:1310`) — there is no module system and no stable symbol identity beyond scena/stage names. Functions (D5 Phase 1 candidate) and modules need identities that are:

- **stable** across recompilation and backend change,
- **attributable** (provenance survives),
- **version-sensitive** (a consumer can pin what it calls),
- **globally unambiguous** without making every local function Registry-visible (transcript caution L2674-2682).

### 3.2 Proposed identity scheme (illustrative)

```
chord://<programme-id>/<module-path>@<module-version>/<symbol-path>
```

- `module-path`: declared in the module header; not derived from filesystem layout (filesystem layout is host policy; module identity is language policy — this separation is what makes multi-file compilation portable, §7 of the assessment report D4).
- `module-version`: author-declared semantic version in the module manifest; **not** content-hash-only, because humans must be able to pin and reason about upgrades. A content digest is carried *alongside* for integrity.
- `symbol-path`: dotted path through the module's exported namespace.
- Identity is assigned at **compile time** from declarations, never inferred from invocation — consistent with the existing principle that discovery does not confer authority (transcript L599, L1805-1811).

### 3.3 Function identity within modules

Functions receive `chord://…/<module>@<version>/<function>` identities plus an **effect signature** (§4) and **result-type schema** (§8). Two functions with the same path but different effect signatures are *different* identities (the effect class is part of the callable contract) — this is what allows a host to negotiate whether it can execute a given function at all (§6, §7).

---

## 4. Effect system — mapping the transcript taxonomy onto existing stage-kind contracts

### 4.1 The transcript proposal

The transcript proposes a six-class effect taxonomy for functions (L2576-2582):

| Effect class | Meaning (transcript) |
|---|---|
| `pure` | No observable effect; same inputs → same outputs |
| `invoke` | Calls tools/personas (side-effecting execution) |
| `memory` | Reads/writes memory stores |
| `knowledge` | Reads/writes knowledge (Lattice-domain) |
| `network` | External network effects |
| `authority` | Governance-relevant acts (admission, authorisation) |

With effect-annotated signatures (L3043-3129) and per-category replay behaviour (L3072-3078: pure functions re-execute on replay; effectful ones replay from journal).

### 4.2 Reconciliation with what exists

Chord already distinguishes computation from effect at the **stage-kind** level (tool/persona/memory/provider stage kinds; governance admission; the BLOCK-SCOPE assessment's PR-inventory effect distinctions). The effect system must **formalise and extend** the existing stage-kind taxonomy, not compete with it:

| Transcript class | Existing anchor | Mapping note |
|---|---|---|
| `pure` | Computation within expression evaluation | New: attaches to *functions*, which do not exist yet |
| `invoke` | `tool:` / persona stages | Existing stage-kind semantics carried forward |
| `memory` | Memory stages; **memory writes currently unreachable from every block** (BLOCK-SCOPE finding, memory divergence `runtime.stage.unsupported_stage_type`) | Memory effect class inherits the existing restriction until separately remediated — the effect system does not widen memory-write authority (commission §7 of the BLOCK commission; no new memory-write authority granted) |
| `knowledge` | Lattice-domain concerns | Lattice retains independent knowledge authority (layering, transcript L4013-4043) |
| `network` | Provider stages (model/provider invocation) | Provider attribution contracts (WS-7 M5) apply |
| `authority` | Governance admission (existing refusal precedence) | Effect declaration never bypasses governance; `authority`-class effects require governance admission as today |

### 4.3 Binding rules

1. Effect classes are **declared, statically checked** on function definitions (AD-11 posture: accept the pure/effectful distinction; align to stage kinds).
2. A caller may only call a function whose effect classes it is itself permitted to carry — composition is checked at compile time.
3. Effect declaration is **admission input, not admission grant** — the three-gate model (§7) still requires host negotiation and governance admission.
4. `pure` is a strong claim: replay may re-execute pure functions (transcript L3072-3078). Mis-declaring an effectful function `pure` is a correctness violation detectable at runtime (journal/effect mismatch) and treated as a loud failure, not silent correction.

---

## 5. Programme capability manifest (illustrative)

### 5.1 Purpose

A **versioned, statically derived** statement of everything a Chord programme requires of its host — produced at compile time, not authored by hand. Per commission §3.5 and the transcript's backend-manifest instinct (L3968-3986): "A runtime should never silently approximate unsupported Chord semantics."

```jsonc
// ILLUSTRATIVE ONLY
{
  "manifest_version": "M.1",
  "programme_id": "chord://example/ledger",
  "language_features": {
    "arithmetic": true,
    "functions": true,
    "modules": ["chord://example/ledger/util@1.0.0"]
  },
  "callbacks": [
    { "name": "on_review", "owner": "stage:review", "trigger": "external",
      "lifetime": "execution", "identity": "chord://example/ledger#on_review",
      "effect_classes": ["invoke"] }
  ],
  "event_emissions": [ { "name": "ledger.updated", "delivery": "outbound-only" } ],
  "signal_routes":   [ { "name": "ledger.pause", "admission": "hook:ledger_gate" } ],
  "hook_subscriptions": [ { "hook": "ledger_gate", "origin": "external-only" } ],
  "effect_classes": ["invoke", "memory"],
  "schemas": { "ledger.entry": "s1" },
  "storage_durability": { "journal": "required", "providers": ["memory:primary"] },
  "placement": { "policy": "local", "failure_domains": [] },
  "runtime_versions": { "kernel": ">=1.0.0" },
  "required_services": ["sutarti.transport", "registry.discovery"],
  "governance_obligations": { "admission": "required", "journal_evidence": "required" }
}
```

### 5.2 Binding properties

1. **Statically derived.** The manifest is computed from source; hand-edits are not authoritative. (For capabilities the compiler cannot prove — e.g. dynamic recipients — see 5.3.)
2. **Requirements, not permissions.** A manifest states what the programme *needs*. It never grants execution authority. Admission remains a separate act (§7) — consistent with "Discovery does not confer execution authority" (transcript L599, L1805-1811) and the existing governance refusal precedence (LE-M4).
3. **Fail-closed by default.** Mandatory capabilities that the host cannot support cause explicit rejection (`host.capability_unsupported` — proposed code, illustrating the existing loudness style, e.g. `runtime.stage.recovery_strategy_unsupported` from LE-M4). Optional capabilities must carry an **explicit declared fallback**; silent approximation is prohibited (transcript L3887 fail-closed analogue; L3968-3986).
4. **Conservative dynamic bounds.** Where recipients, event names or effect targets are dynamic, the manifest declares the conservative envelope (e.g. `event_emissions: ["ledger.*"]`); undeclared dynamic behaviour is a compile-time rejection.

---

## 6. Host/backend capability manifest (illustrative)

Extends the transcript's sketch (L3968-3986) into the same versioned shape:

```jsonc
// ILLUSTRATIVE ONLY
{
  "manifest_version": "H.1",
  "host_id": "chorais-reference",
  "kernel_version": "1.0.0",
  "language_features": { "arithmetic": true, "functions": true, "modules": true },
  "transport": { "sutarti": "in-process" },
  "durability": { "journal": "in-memory", "checkpoint": false, "pause12": true },
  "distributed": { "multi_node": false, "mesh_qualifiers": [] },
  "natos": { "envelope_versions": ["1.0.0", "2.0"], "bridge": false },
  "governance": { "admission": true, "journal_evidence": true },
  "foreign_adapters": []
}
```

Negotiation rule: the **intersection** of programme requirements and host capabilities defines the executable surface; anything in the programme manifest outside the intersection is either (a) covered by a declared fallback, (b) rejected loud, or (c) routed to governance admission where governance-relevant. The negotiation result is itself recorded evidence (which intersection was agreed) so post-hoc review can see what the host claimed.

Honesty note carried forward: today's reference host would declare `journal: in-memory`, `checkpoint: false`, `multi_node: false`, `natos.bridge: false` — the manifest makes the gaps the assessment report already recorded (in-memory journal, one-way NATOS v1→v1 converter only, no multi-node transport) *visible and negotiable* instead of implicit. This is exactly the intended function of the manifest layer.

---

## 7. Three admission gates

Commission §3.5 defines three distinct gates. They are kept strictly separate because they answer different questions and are owned by different authorities:

| Gate | Question answered | Owner | Evidence produced |
|---|---|---|---|
| **G1 Compilation validation** | Is the programme internally valid against the language contract (grammar, IR, types, effects, manifests well-formed and complete)? | Compiler | Programme capability manifest + compile evidence |
| **G2 Host support negotiation** | Does the target host/backend support everything the programme mandates (or a declared fallback)? | Host, via manifest intersection | Negotiation record (§6) |
| **G3 Independent governance admission** | Is this execution *permitted* — security, authority, policy? | GOV (existing governance refusal precedence) | Governance decision evidence (as today) |

Binding rules:

1. Gates are **ordered and independent**: G1 passing never implies G2; G2 passing never implies G3. A programme can be valid, supported and still refused.
2. No gate may be collapsed into another. In particular, a host must never fold governance into capability negotiation — G3 is always a separate decision, preserving the existing hierarchy: governance/security precedence above everything (LE-M4 accepted hierarchy).
3. **A manifest is a statement of requirements, never a grant of permission** (commission §3.5; restated here as the section's controlling sentence).
4. Foreign adapters (D6 of the assessment report; transcript L1605-1647) participate in G2 but can never satisfy G3 — governance admission for foreign-executed capabilities remains a GOV question, and weaker adapter guarantees (replay, cancellation, identity) must be disclosed in the negotiation record, not assumed.

> **Addendum note (2026-12-22).** The Authority's C-1 clarification (`CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01.md` §10) independently reaffirms this three-gate model — compilation validation, host capability validation, governance admission as distinct gates, with "the compiler should not silently weaken a required capability to make the programme executable" — and extends the capability-extraction table to `callback` (internal continuation and scheduling), `event`/`signal` (outbound publication/routing) and `hook` (external subscription and admission). The hook-origin negotiation interface is refined per addendum §6: the external-origin boundary is defined by **execution ownership**, not process/machine/organisational topology.

---

## 8. Error and result channels

### 8.1 Result channel

- **Multiple named returns** (transcript L3283-3341; named returns as addressable outputs L3328-3341; assessment report AD-04): a function's successful return is a typed record whose named fields are addressable by callers.
- **Atomic successful-return publication** (transcript L3569-3597): all named outputs become visible together; partial results would be a separately declared capability, never an accident of evaluation order. This mirrors the existing single-assignment publication discipline of `define` (LE-M2) — publication is complete-or-not.
- Errors are **not** return values. "Go's error-handling model [is] one of the things I would deliberately avoid" (transcript L3283ff); the decision recorded there — a **separate `throws` channel** — is adopted as the drafting position (transcript L3362-3367; "My preference is the second" L3711-3722).

### 8.2 Error channel — WS-7 mapping (mandatory)

Language-level typed errors map onto the **WS-7 canonical error taxonomy**, never alongside it (commission §4 AD-04 posture; non-goal 8 of D1):

- Typed error definitions (transcript L3385-3390) declare *programme-level* error kinds; each maps to a canonical taxonomy class at lowering.
- Exhaustive handling (transcript L3444-3452) is checked statically: every caller either handles all declared error kinds or propagates (`?` with contract compatibility, transcript L3511-3530 — a caller may propagate only error kinds its own signature declares).
- Propagation is **attribution-preserving**: original diagnostic identity and error provenance survive across the channel exactly as WS-7 requires today (original diagnostic identity; canonical error taxonomy preservation — LE-M4 accepted).
- Indeterminate outcomes are a third channel state, not an error kind: `OutcomeUnknown(execution_id)` is distinct from `Timeout` (transcript L3480-3500) and carries the restart semantics of D4 §5 — "Chord must not blindly repeat the operation" (L3560-3567).

---

## 9. Deterministic serialisation and conformance vectors

### 9.1 Serialisation contract (condition C-1 of §2)

A frozen, versioned, byte-stable serialisation for: ExpressionIR (§1), Canonical Scena (`__ir_type`-tagged JSON as-built, formalised), capability manifests (§5-§6), module identities (§3), and journal evidence formats. Properties:

1. **Versioned** — every artefact declares its schema version; consumers reject unknown versions loud.
2. **Byte-stable** — identical inputs produce identical bytes on every backend; the existing determinism-hardening duplication (hardening.py / determinism_hardening.py duplicate serializer logic) is a consolidation target, not a pattern to extend.
3. **Golden-vector-tested** — the same golden Chord sources must produce byte-identical IR/manifest serialisations on the Python reference backend and every future backend (Go kernel first, D5 Phase 3).

### 9.2 Conformance vectors (FM-M9 precedent)

Backend conformance is evidenced the way FM-M9 evidences production conformance:

- **Golden parity**: each backend executes the canonical golden corpus (WS-LE M5 fixture corpus: G01..G18 / D01..D16 / I01..I10 where they exercise IR-observable behaviour) and produces equivalent observable results.
- **Dark parity**: each backend rejects the same dark corpus with equivalent typed failures — a backend that "passes" a dark fixture by accepting it fails conformance. (Dark-fidelity rule from the LE-M5 corpus addendum §7, restated as a cross-backend requirement.)
- **Serialisation parity**: byte-identical IR/manifest output for the same sources.
- **Replay parity**: zero-call recorded replay on every backend (WS-7 M6 contract carried forward).

### 9.3 What serialisation does NOT promise

Cross-runtime **checkpoint migration** is explicitly not promised by this layer (transcript L3892-3927; assessment report D6). Serialisation makes *artefacts* portable; durable execution migration is a separate future guarantee requiring the durability substrate (D4, D5 Phase 4) and is prohibited until separately commissioned (Pause #12).

---

## 10. Explicit non-actions of this document

- No grammar, parser, AST, FileIR, EffectiveIR, Canonical Scena, journal, NATOS schema, manifest or certified-surface change is made.
- No ExpressionIR, capability manifest, identity scheme or effect system exists in code as a result of this document.
- `PredicateIR.expression` is untouched; its replacement is a Phase 2 ratification subject (D5).
- Pause #12, XM8 (`43060214…`/405/LOCKED), M7 pins, the thirteen standing pauses, and FCQR statuses (R-31/R-32 OPEN/DEFERRED; R-17/R-27/R-29/R-30 OPEN; R-28 CLOSED) are unchanged.
- All schemas above are drafting targets; nothing here is ratified, implemented or emitted by any tool.

**STOP at Authority review.**

---

End of D3.

CHORD-IR-AND-CAPABILITY-MANIFEST-CONTRACT-PROPOSAL-01
