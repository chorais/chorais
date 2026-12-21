# HITL-3 / Batch M — M.1A Drift Classification (EBNF ↔ ANTLR4)

**Tranche:** Batch M — Phase M.1 (Unified Grammar Model)
**Rule:** M.1A — Grammar Reconciliation Must Preserve Runtime Reality (user,
2026-09-25; session log §10.9)
**Standing rule M-S7:** contradictions/clarifications are paused and raised,
never silently resolved — this document opens with the contradictions register.
**Status:** 🟢 RATIFIED (user, 2026-09-25) — table approved in full; C-1…C-7
ruled (session log §13.2); mutation gate UNLOCKED; execution follows §7 order
with U1/U4 gates. **M-S7 pause protocol remains active.**

**Ruling annotations:** C-1 optional-colon both sides · C-2 interpolation is
officially lexical · C-3 **Option A (superset)** chosen · C-4 EBNF modernises
to runtime tag shape · C-5 **Spec Wins** — literals only, EBNF narrows, G4
remains correct · C-6 reservation ratified + additional reserved-word-growth
reconcile guard · C-7 confirmed (unified stack; R-4 in force).
**Source data:** `docs/design/cognition/state-of-the-union.md` §3.3–§3.5
(101 drift rows; 23 non-benign) — cited below as SotU §x.y.
**Reconciliation machinery:** SotU §3.9 12-step plan; canonical artefact
contract (EBNF = language spec; shipped G4 = generated artefact, body of truth
= static emitter `grammar_text`, hash-pinned).

---

## 1. Scope & method

This document classifies **every non-benign drift row** (23 of 101) under the
M.1A taxonomy, proposes the reconciliation direction and the concrete
mutation per row, and lists every gate that must close before that mutation
executes. It is read-only analysis; per-row mutation happens only after
tech-lead sign-off, in SotU §3.9 step order.

Row accounting (SotU §3.8): breaking 19 + structural 3 + semantic 1 = 23.
The node-models/execution/memory drift is a single drift-table row spanning
three constructs — classified once, applied ×3.

---

## 2. Contradictions & Clarification Register (M-S7)

Surfaced per M-S6/M-S7 with evidence. Items C-1…C-5 are folded into the
classification below but are called out here because each represents **spec
text that was never modernised while the language/runtime moved**, or a
ruling the tech lead must make explicitly.

| # | Contradiction | Evidence | Proposed disposition | Ruling needed |
|---|---|---|---|---|
| **C-1** | **OverrideEntry alt1 colon — spec out of sync with pinned runtime.** EBNF alt1 has no colon production (`NameWithVersion _ Map`, spec/chord.ebnf:735-736); G4 requires colon (Chord.g4:906-909); the shipped fixture pins the colon form `overrides { Writer@1.2: { … } }` (`tests/unit/test_ast.py:320`). The spec was never modernised when this behaviour was pinned. | Spec vs fixture | **Historical Artifact** — uniform optional colon in both grammars (row 19). | Confirm classification; confirm no further spec text needs modernising to match pinned fixtures. |
| **C-2** | **Interpolation — spec promises a grammar-level feature the runtime never implemented.** EBNF `InterpolatedString`/`Interpolation`/`FormatSpec` (spec/chord.ebnf:90-95) vs runtime lexical absorption + AST-builder post-parse (Chord.g4:1201/1208; `tests/unit/test_ast.py:289-296`). | Spec vs runtime | **Runtime Wins** — remove the spec rules; document the lexical/post-parse story (rows 20-22). | Confirm the lexical story is the intended end-state, not a structural feature to implement later. |
| **C-3** | **NumberLiteral — runtime diverged in both directions.** EBNF allows `+` sign, G4 rejects it; G4 accepts int-exponent `5e3`, EBNF rejects it (spec/chord.ebnf:55-59 vs Chord.g4:1202). | Spec vs runtime, both directions | **Historical Artifact** — unified literal; sub-policy A (superset: sign + int-exponent) or B (EBNF semantics: exponent float-only). | Pick A or B (proposal: A, per §5.11). |
| **C-4** | **Heredoc terminator shape.** EBNF allows 1-char tags (`<<A`…`A`), G4 requires 2+ and allows `_`-leading tags (spec/chord.ebnf:108-120 vs Chord.g4:1208). | Spec vs runtime | **Runtime Wins** — EBNF `TerminatorId` → `[A-Z_][A-Z0-9_]+` (row 8). | Confirm `_`-leading tags are intended; xm2 negative `<<bad` stays negative either way (`tests/chord/syntax/test_parser_diagnostics_xm2.py:136-143`). |
| **C-5** | **`true`/`false`/`null` as reference/map-key members.** EBNF-as-written admits them via `ReservedKeyword` (spec/chord.ebnf:25-46, 48-49); G4 lexes them as BOOLEAN/NULL literals (`Chord.g4`). | Spec-as-written vs runtime | Keep literal-typed and **non-key in both** grammars; EBNF `ReferencePart`/key rules narrowed accordingly (row 4, sub-ruling c). | Explicit sign-off — this **mutates the spec text** inside a Spec-Wins package. |
| **C-6** | **41 G4-only reserved words — reservation intent.** G4 lexes 41 words as keywords (Chord.g4:1087-1180); EBNF accepts all as identifiers (spec/chord.ebnf:17). Ratifying makes previously-EBNF-valid identifiers (`safety`, `as`, `graph`, …) invalid everywhere. | Runtime stricter than spec | **Runtime Wins** — ratify the reservation set into EBNF `ReservedKeyword` (row 3). | Confirm ratifying the full 41-word reservation set is intended (C-Q3 permits keyword alignment; persona field tokens are explicit tokens and unaffected). |
| **C-7** | **Charter's four-parser regeneration line vs single parser stack.** M.0 found no separate hydration / runtime-envelope / cluster parser artefacts (SotU §3.2, §3.6); the single rebuild pipeline + gates is the live stack; R-4 excludes envelope grammar. | Charter vs M.0 finding | Treat charter line as satisfied by unified stack + gates (recorded §13.1). | Confirm, or name artefacts GC should look for. |
| **C-8** | **`latest` implicit-literal behaviour unverified (U1).** G4 `version : … \| 'latest'` exists; its AST/runtime semantics were not exercised in M.0 (no ANTLR run). | Unknown | Gate row 2 (Version) finalisation on the post-regen ANTLR run. | None now; surface result when gate closes. |
| **C-9** | **Fixture/golden usage surveys outstanding (U4 family).** `@`-graph-edges, non-map `identity:` values, `providers:` non-map values, 1-char/`_`-lead heredoc tags, signed/int-exponent numbers. | Unknown | Read-only surveys run before affected rows mutate; results appended here before mutation. | None now. |

Also noted (cosmetic): `spec/chord.ebnf` ends without a trailing newline
(SotU §3.3.7 OverrideEntry row); fixed during the mutation pass, no semantic
effect.

## 3. M.1A rule (recorded verbatim, user 2026-09-25)

> I want one addition to the M.1 charter.
>
> **M.1A — Grammar Reconciliation Must Preserve Runtime Reality**
>
> The report exposed that: G4 is the live runtime parser. EBNF is the language
> specification.
>
> M.1 must therefore classify every drift as:
>
> - **Spec Wins** — EBNF is correct. G4 changes.
> - **Runtime Wins** — G4 represents actual intended behaviour. EBNF changes.
> - **Historical Artifact** — Both are wrong. Replace with new reconciled form.
>
> I do not want mechanical "make EBNF equal G4" behaviour. Every non-benign
> drift must be explicitly classified.

### Conventions

- **Mutations target bodies of truth, not shipped artefacts directly:**
  - G4 mutations are made in the static emitter's inline `grammar_text`
    (`scripts/generate_chord_g4_from_spec.py`); `chord/grammar/Chord.g4` is
    then regenerated via `scripts/rebuild_chord_parser.sh`. Direct `Chord.g4`
    edits are prohibited.
  - EBNF mutations are made in `spec/chord.ebnf` (authoritative spec file).
- **Spec Wins** → G4-side change; EBNF untouched unless a sub-ruling is
  explicitly flagged (as in C-5).
- **Runtime Wins** → EBNF-side change or spec prose; G4 unchanged (deleting
  dead G4 code is cleanup inside a Runtime-Wins package, not a parse change).
- **Historical Artifact** → both sides replaced by one reconciled form.
- **Gates:** survey unknowns (§6) must close before the affected row mutates;
  exercised rows' fixtures/goldens may shift (SotU §3.9 steps 11-12; xm8
  ratification protocol for pinned hashes).

## 4. Master classification table (23 non-benign rows)

| # | Construct (SotU ref) | Drift type | M.1A classification | G4 mutation (via emitter) | EBNF mutation | Gate |
|---|---|---|---|---|---|---|
| 1 | Identifier (§3.3.0) | breaking [latent] | **Spec Wins** | `IDENTIFIER` → `[a-zA-Z][a-zA-Z0-9_-]*` (drop `_` lead) | none | none (M.0: no fixture relies on `_`-lead) |
| 2 | Version (§3.3.0) | breaking [latent] | **Spec Wins** | version → unsigned int chain `INT ('.' INT)* \| 'latest'`, decoupled from `NUMBER_LITERAL` | none | C-8/U1; survey signed/exponent versions |
| 3 | G4-only reserved words ×41 (§3.3.0, §3.5.4 Table C) | breaking [latent] | **Runtime Wins** | none | EBNF `ReservedKeyword` += the 41 words | C-6 sign-off |
| 4 | ReferencePart (§3.3.0) | breaking [exercised] | **Spec Wins** (sub-rulings a/b/c — §5.1) | `mapKey` += the 13 Table-B word tokens; `true`/`false`/`null` stay literal-typed, non-key | prose: reservation convention; key rules stated on the ReferencePart set minus literals (C-5) | ALL(*) ambiguity re-check (graphBlock, mapEntry) post-regen |
| 5 | Reference (§3.3.0) | breaking [latent] | **Spec Wins** | none — resolved by row 4 (`mapKey` ≡ `ReferencePart`) | none | covered by row 4 |
| 6 | NumberLiteral sign/exponent (§3.3.0) | breaking [latent] | **Historical Artifact** | unified literal — §5.11 | unified literal — §5.11 | C-3 pick A/B; survey signed/int-exponent usage |
| 7 | MapEntry (§3.3.1) | breaking [exercised] | **Spec Wins** | none — keys resolved by row 4; preserve alternative order (SotU §3.4 row 2) | none | covered by row 4 |
| 8 | Heredoc tag shape (§3.3.1) | breaking [latent] | **Runtime Wins** | none | `TerminatorId` → `[A-Z_][A-Z0-9_]+`; prose: `[ \t]*` indent tolerance + terminator-line semantics | C-4 sign-off; survey 1-char / `_`-lead tags; xm2 `<<bad` stays negative |
| 9 | IdentityField (§3.3.2, frozen persona) | breaking [latent] | **Spec Wins — R-1 RULED** | `identityField : IDENTITY (COLON)? mapValue` | none (already `IdentityField ::= "identity" _ [":" _] Map`) | survey non-map `identity:` fixtures; goldens may shift (xm8) |
| 10 | ScenaInvocationArg (§3.3.5) | breaking [exercised] | **Spec Wins** | none — covered by row 4 | none | L-Q9(c) root cause closes |
| 11 | ScenaResourcesBlock family (§3.3.5) | breaking [latent] | **Spec Wins** | none — covered by row 4 | none | covered by row 4 |
| 12 | ScenaProvidersBlock / Entry (§3.3.5) | breaking [latent] | **Spec Wins — R-C HYBRID RULED** | `mapKey COLON mapValue` (narrow from `value`) — **DONE, stays** | none | **CLOSED (R-C)**: authored Map canonical; legacy string = hydration-boundary compat, contract-tested (§5.4) |
| 13 | AssemblyInputsField (§3.3.7) | breaking [latent] | **Historical Artifact** | `INPUTS (COLON)? mapValue` | `inputs [":" _] Map` | none |
| 14 | AssemblyOutputsField (§3.3.7) | breaking [latent] | **Historical Artifact** | `(OUTPUT \| OUTPUTS) (COLON)? mapValue` | `("output" \| "outputs") [":" _] Map` | none |
| 15 | GraphEdge (§3.3.7) | breaking [latent] | **Historical Artifact** | keep `(mapKey \| nameWithVersion) ARROW (…)` (≡ post-row-4) | extend: `EdgeEndpoint ::= ReferencePart \| NameWithVersion`; `GraphEdge ::= EdgeEndpoint "->" EdgeEndpoint` | survey `@`-edges before EBNF extension ratified |
| 16 | GraphDirective (§3.3.7) | breaking [latent] | **Spec Wins** | none — key side covered by row 4; value side `mapValue` ≡ Map shape (verified: `mapValue : LBRACE (mapEntry (COMMA? mapEntry)*)? RBRACE`, Chord.g4:957-960) | none | covered by row 4 |
| 17 | GenericBlockField (§3.3.7) | breaking [latent] | **Spec Wins** | none — covered by row 4 | none | covered by row 4 |
| 18 | NodeModels / NodeExecution / NodeMemory (§3.3.7, ×3) | breaking [latent] | **Historical Artifact** | `MODELS \| EXECUTION \| MEMORY (COLON)? mapValue` | `models \| execution \| memory [":" _] Map` | none |
| 19 | OverrideEntry alt1 (§3.3.7) | breaking [exercised] | **Historical Artifact** | `nameWithVersion (COLON)? mapValue` | alt1 `NameWithVersion [":" _] Map` (alt2 ≡ benign) | fixture `tests/unit/test_ast.py:320` (colon form) remains valid |
| 20 | StringValue (§3.3.1) | structural | **Runtime Wins** | none | `StringValue ::= StringLiteral \| Heredoc`; delete InterpolatedString/Interpolation/FormatSpec (lines 90-95) | C-2 sign-off; `test_ast.py:289-296` pins lexical story |
| 21 | InterpolatedString / Interpolation / FormatSpec G4 orphans (§3.3.1) | structural (dead code) | **Runtime Wins** | delete orphan rules 937-951 | (covered by row 20) | orphan-detector lint (SotU §3.9 step 3) passes post-deletion |
| 22 | RawPrefix / Tag (§3.3.1) | structural (EBNF-internal orphan) | **Runtime Wins** | none | delete `RawPrefix ::= "RAW:"` (line 111); Tag folded into terminator | C-2 sign-off; RAW not supported today; future ruling post-M.1 |
| 23 | Comment — block greediness (§3.3.0) | semantic (edge) | **Runtime Wins** | none | prose: block comment terminates at first `*/` (non-greedy); line-comment trailing-newline note | none |

**Tally:** Spec Wins 11 · Runtime Wins 6 · Historical Artifact 6 = 23.

## 5. Cluster rationale

### 5.1 Key/keyword surface (rows 3, 4, 5, 7, 10, 11, 16, 17) — the dominant class

**Root cause (SotU §3.8 finding 1):** EBNF `ReferencePart` accepts all 61
reserved words (spec/chord.ebnf:48-49) and EBNF `Identifier` is
sibling-ambiguous about reserved spellings; G4 `mapKey` excludes 16 of the 61
(13 word tokens + `true`/`false`/`null` lexed as BOOLEAN/NULL — Table B,
§3.5.3) — and 41 G4-only keywords (Table C, §3.5.4) have no EBNF counterpart
at all.

- **Sub-ruling (a) — Spec Wins:** widen G4 `mapKey` with the 13 Table-B word
  tokens (`timeout, with, parallel, wait, aggregate, continue, partial,
  freeze, inheritance, visibility, imports, capabilities, override`). Closes
  the exercised class; the L-Q9(c) `timeout` kwarg/map-key collisions close
  here (Batch-L log:1181-1183; `default_timeout` fixture revert).
- **Sub-ruling (b) — Runtime Wins (row 3):** ratify the 41 G4-only words into
  EBNF `ReservedKeyword` (C-Q3 permits keyword alignment). The enforcement
  difference (EBNF context-based vs G4 lexer priority, SotU §3.4 row 5) is
  documented in spec prose; the extended reconcile lint asserts word-set
  parity. Persona bodies are unaffected (persona fields are explicit tokens,
  not IDENTIFIER).
- **Sub-ruling (c) — flagged EBNF clarification (C-5):** `true`/`false`/`null`
  remain literal-typed and **non-key in both** grammars; EBNF `ReferencePart`
  and key-bearing rules are stated on the ReferencePart set minus
  literal-typed words. This narrows EBNF text — surfaced for sign-off.
- **Net effect:** `mapKey` ≡ `ReferencePart` (minus literals) in both
  grammars; `args { timeout: 30 }` valid in both; `routing { routing: x }`
  remains valid in both.
- **Risk:** ALL(*) ambiguity shifts in `graphBlock` (edge vs directive) and
  `mapEntry` alt-prefixes — re-verified by ANTLR run + `chord-sanity` after
  regen (SotU §3.9 step 4). Alternative order preserved (SotU §3.4 row 2).

### 5.2 IdentityField (row 9) — Spec Wins, R-1 RULED

G4 `identityField : IDENTITY (COLON)? value` → `… (COLON)? mapValue`; EBNF
unchanged (already Map, optional colon per spec/chord.ebnf:167).
`identity: "foo"` / `identity: 123` become invalid. The single frozen-persona
divergence closes under R-1 with sign-off recorded (§10.9). Gate: survey
non-map `identity:` values in fixtures/goldens/examples; goldens may shift
(xm8 protocol).

### 5.3 Version width (row 2) — Spec Wins

G4 `version` := unsigned int chain `INT ('.' INT)* | 'latest'`, decoupled from
`NUMBER_LITERAL`. `foo@-1`, `foo@1e3` become invalid. Rationale (R-1 spirit):
versions are release identifiers, not arithmetic. Gate: `latest` semantics
verified on the post-regen ANTLR run (U1/C-8).

### 5.4 ScenaProvidersEntry (row 12) — R-C Hybrid, CLOSED

> **CLOSED (2026-09-25, ruling R-C Hybrid — session log §13.6/§13.7):** the
> M-S7 pause was resolved by tech-lead ruling **R-C (Hybrid)**:
> R-A rejected, R-B rejected.
> - **Authored source: Map form is canonical.** The emitter stays at the
>   ratified `mapKey COLON mapValue` narrowing (no grammar mutation; rebuild
>   not required).
> - **Hydration: legacy string form is an explicit, documented compatibility
>   pathway** at the `RuntimeHydrationLayer._hydrate_providers` boundary —
>   map values require a non-empty `provider` key (residual keys become the
>   instance's runtime `config`); string values hydrate as before.
> - **Recorded outcome:** both forms canonicalise to the single internal form
>   `provider_config[alias] = backend_name` with an empty instance `config`
>   (intentional canonicalisation, not identical authored semantics).
>   Residual map keys are semantically preserved on the instance config.
> - **Contract test pair pinned:**
>   `tests/test_hitl_3_batch_m_provider_contract.py` (8 tests) — authored map
>   form parses + hydrates; legacy string form hydrates at the boundary
>   (injected as `StringIR` — authored string form is a parse error);
>   `to_canonical_dict()` equality asserted; negative pins for parse-illegal
>   string form, missing `provider` key, empty backend name, non-string value.
> - **Corpus modernised (M-S2):** the 8 string-form surfaces (§6.2) converted
>   to canonical Map form; chord-sanity 77/77; targeted suites green.
> Future ownership: **M.2 provider-surface unification**.

Narrow G4 `mapKey COLON value` → `mapKey COLON mapValue`: `providers: foo` /
`providers: [a]` become invalid; EBNF already requires a Map
(spec/chord.ebnf:514-518). Gate: survey for non-map `providers:` fixtures.

### 5.5 Identifier leading-underscore (row 1) — Spec Wins

G4 `IDENTIFIER` loses the `_` lead: `[a-zA-Z][a-zA-Z0-9_-]*`. `_foo` becomes
invalid in both. Latent-only; M.0 verified no fixture reliance.

### 5.6 Interpolation cluster (rows 20-22) — Runtime Wins (lexical story)

The runtime's lexical reality is ratified: `${…}`/`{{…}}` are absorbed into
`STRING_LITERAL`/`HEREDOC` and post-parsed by the AST builder
(`tests/unit/test_ast.py:289-296` pins structured interpolation nodes from a
heredoc). Mutations: EBNF `StringValue ::= StringLiteral | Heredoc`; delete
EBNF `InterpolatedString`/`Interpolation`/`FormatSpec` (lines 90-95) and
`RawPrefix ::= "RAW:"` (line 111, EBNF-internal orphan); delete the four
orphan G4 rules 937-951. Spec prose documents the post-parse interpolation
points and that RAW is not supported today. Closes SotU §3.9 step 6; the
orphan-detector lint must pass post-deletion.

### 5.7 Heredoc tag shape (row 8) — Runtime Wins

EBNF `TerminatorId` → `[A-Z_][A-Z0-9_]+` (G4 shape ratified: 2+ chars,
`_`-leading allowed). Spec prose documents the `[ \t]*` indent tolerance and
first-terminator-wins body semantics (≡ per SotU §3.4 row 8).
`tests/chord/syntax/test_parser_diagnostics_xm2.py:136-143` (`<<bad`)
remains negative in both grammars. Gates: C-4 sign-off; survey for 1-char /
`_`-leading tags before mutating.

### 5.8 Block-comment greediness (row 23) — Runtime Wins

Prose-only: EBNF block-comment semantics amended to non-greedy (first `*/`
terminates), matching G4 `.*?` and runtime behaviour; the EBNF line-comment
trailing-newline consumption is documented as inconsequential. **No parser
change.**

### 5.9 Colon cluster (rows 13, 14, 18, 19) — Historical Artifact

Both grammars converge on a uniform optional colon. EBNF gains `[":" _]`
(inputs, outputs, models/execution/memory, OverrideEntry alt1); G4 relaxes
`COLON` → `(COLON)?` at the same sites (Chord.g4:802-808, 886-896, 907).
Fixture evidence: `tests/unit/test_ast.py:320` pins the colon form
(`Writer@1.2: { … }`) — remains valid under optional; M.0 verified no
colon-less node-field fixtures (`analyst.chord:193` and
`assembly_full_test.chord:22` are persona-/assembly-level optional-colon
rules, not node-level). No golden AST-shape change expected (colon optional);
verified via the AST-model diff.

### 5.10 GraphEdge (row 15) — Historical Artifact

Reconciled form in both grammars: `EdgeEndpoint ::= ReferencePart |
NameWithVersion`; `GraphEdge ::= EdgeEndpoint "->" EdgeEndpoint`. G4 already
has the shape (`(mapKey | nameWithVersion) ARROW (… )`, Chord.g4:830-832) and
is ≡ once `mapKey` ≡ `ReferencePart` (§5.1a); EBNF extends with the
`NameWithVersion` endpoint. Gate: survey `@`-edge usage before the EBNF
extension is ratified (if no fixture uses `@`-edges, the tech lead may instead
narrow G4 — flagged as the alternative).

### 5.11 NumberLiteral (row 6) — Historical Artifact

Both grammars replace their literal definitions with one unified form.
- **Option A (proposed, C-3):** superset — sign `[+-]` (EBNF reality) +
  exponent on both ints and floats (G4 reality): `[+-]? Digit+ ('.' Digit+)?
  ([eE] [+-]? Digit+)?`; float still requires fraction digits. Both sides
  change: EBNF gains int-exponent, G4 gains `+`.
- **Option B:** EBNF semantics (exponent float-only, sign kept) — collapses
  the row to Spec Wins (G4-only change).
Gate: survey signed / int-exponent literals in fixtures before mutating;
ANTLR check after.

---

## 6. Survey gates (read-only; close before affected rows mutate)

| Gate | Unknown (SotU §6) | Method | Gates |
|---|---|---|---|
| **G1** | `latest` implicit-literal AST/runtime semantics (U1) | post-regen ANTLR run + fixture sweep | row 2 |
| **G2** | non-map `identity:` values | read-only survey: `tests/`, `examples/`, goldens | row 9 |
| **G3** | `@`-version graph edges (`Main@1.0 -> Sub`) usage | read-only survey: `tests/`, `examples/` | row 15 (EBNF extension vs G4 narrowing) |
| **G4** | non-map `providers:` values | read-only survey | row 12 |
| **G5** | 1-char / `_`-leading heredoc tags | read-only survey of fixtures/goldens | row 8 |
| **G6** | signed (`+5`) / int-exponent (`5e3`) number literals | read-only survey | row 6 |
| **G7** | xm2 negative pins | `tests/chord/syntax/test_parser_diagnostics_xm2.py:136-143` must remain failing after row 8 | row 8 |
| **G8** | golden/xm8 pins | L-Q9(c) `b2aec57a…`, x2021 `b58ea379…`/`f852eeb2…` — regenerate only via ratification if AST shapes change (plausible triggers: rows 2, 6, 9) | steps 11-12 |

### 6.1 Gate closure record (pre-mutation, 2026-09-25)

- **G1 / U1 — CLOSED** (verified against the live parser with
  `.fugue/history/HITL-3/Batch-M/u1-verify.py`, 38 cases, shapes derived
  from real fixtures; baseline saved as `u1-baseline.txt`):
  - `@latest` parses; version AST node is `{"name": …, "version": "latest"}` —
    identical shape to numeric versions (string value, no token-type leak).
  - `latest` lexes as the implicit `'latest'` literal and **globally shadows
    `IDENTIFIER`**: `persona > latest@1.0 {}` fails ("no viable alternative
    near 'latest'"); `latest` as a map key fails. EBNF `Identifier` still
    accepts `latest` — recorded as a known reservation asymmetry; row 2 keeps
    the implicit literal (no EBNF reservation added).
  - `@-1`, `@1e3`, `@1.5e2` currently ACCEPTED (row-2 drift confirmed at
    runtime); `@1`, `@1.2`, `@1.2.3` accepted.
  - `+5` fails lexically today (no `+` in `NUMBER_LITERAL`; no PLUS token) →
    C-3 Option A is purely additive.
  - kwarg `timeout: 30` fails; `default_timeout: 30` OK (row-4 root cause
    confirmed at runtime).
  - `providers` str/list accepted today (row-12 narrowing target).
  - `identity: "foo" | 123 | [1]` accepted today; both map forms OK
    (G2 closed by survey — all-map corpus).
  - colon-less `inputs`/`outputs`/`override` fail today; colon forms pass
    (rows 13/14/19 confirmed).
  - heredoc `<<EOF` passes; 1-char `<<E` fails today (row-8 runtime shape
    confirmed); `<<bad` stays negative (G7).
  - U4 surveys closed earlier this phase: identity all map-form; `@`-version
    edges exercised (`tests/fixtures/persona/test_inheritance.chord:62,76`);
    providers all map-form; heredoc tags only `<<EOF`/`<<bad`; no signed or
    exponent numbers in fixtures (C-3 additive).
- **Timeout ruling (user, live)**: the Chord timeout parameter is
  DURATION-based — `timeoutClause : TIMEOUT DURATION_LITERAL timeoutMode`
  (emitter L506-508); `ast.py:1441` consumes DURATION via
  `_duration_literal_to_ms`. Numeric mutations do not touch the timeout
  surface.
- **Row-2 implementation ruling (executor, grounded in U1/G1):** version is
  decoupled from the wide value literal at the LEXER: `NUMBER_LITERAL`
  becomes the version-shaped unsigned literal (`INT ('.' INT)?`; the version
  rule's DOT chain stays verbatim for multi-part versions) and a new
  `WIDE_NUMBER : ('+'|'-')? INT ('.' INT)? ([eE] [+-]? INT)?` carries the
  C-3 Option-A value set; `primitiveValue` gains the `WIDE_NUMBER`
  alternative and `ast.py visitPrimitiveValue` gains the matching branch.
  Rationale: a separate version token placed before/after `NUMBER_LITERAL`
  loses a tie (`@1.2` vs value `1.2` are lexically identical; ties resolve by
  rule order), breaking one side; reshaping `NUMBER_LITERAL` itself avoids
  all ties — ints and dot-floats in value positions keep the
  `NUMBER_LITERAL` token type (golden-stable), while `@-1`, `@1e3`, `@1.5e2`
  now fail as versions and `+5` becomes valid. Token-name-level check: no
  new word literals are introduced, so the keyword gate is unaffected.
- **Benign-scope confirmation**: SotU L650 classifies
  `NodeArgsField/NodeRoutingField/NodeProvidersField` as benign (G4-wider
  colon) — excluded from the colon-cluster mutation set; no M-S7 pause.

### 6.2 U4 providers survey — COMPLETED (2026-09-25, post-mutation)

The pre-mutation §6.1 note "providers all map-form" was **wrong** — the
original survey scoped `tests/`/`examples/` fixture files only and missed
(1) `tests/fixtures/persona/test_inheritance.chord` non-map entries and (2)
the live test tree `chorais/tests/` (inline chord snippets). Full re-survey
(`u4-providers-survey.txt`, `u4-providers-context.txt` in the Batch M folder):

**Corpus by surface (all `providers` occurrences, `.wt-prek` excluded):**

| Surface | Form | Locations | Row-12 impact |
|---|---|---|---|
| scena providers, map value | `llm: { vendor: "openai" … }` | `tests/fixtures/scena/providers.chord`, `scena/full.chord`, `breakthrough/sky_blue.chord:101`, `examples/chord/{provider,mcp,replay_inspection}.chord` | none (parses) |
| scena providers, **string value** | `llm: "openai-gpt4"` | `tests/fixtures/persona/test_inheritance.chord:10,37` | **PARSE FAIL** |
| scena providers, string value (inline test snippets) | `llm: "openai-gpt4"` (+`search: "google"`) | `tests/test_h3_inheritance.py:24-26,41-44`, `tests/test_hitl_3_batch_i_{execution_envelope,runtime_cli,runtime_hydration,runtime_validation}.py`, `tests/test_hitl_3_batch_k_runtime_hydration.py:209-213`, `scripts/dev-utilities/run_test.py:20-24,37-41` | **PARSE FAIL** (7 files) |
| chorus providers block | Map-wrapping block, scalar entries | `tests/fixtures/chorus/{full,full_2part,literals}.chord` | none (`chorusProvidersBlock ::= PROVIDERS (COLON)? mapValue`; scalars live *inside* `mapEntry`) |
| node providers field | Map-wrapping field, scalar entries | `breakthrough/sky_blue.chord:54-56` | none (`nodeProvidersField` same shape) |
| expansion providers body | `mapEntry` fields | `tests/fixtures/expansions/valid/providers_defaults.chord` | none (`expansionMapField : mapEntry`) |

**Runtime constraint (decisive):**
`chorais/runtime/hydration.py:818-828` — `_hydrate_providers` does
`provider_name = value_to_python(values[alias])` and **raises
`ProviderHydrationError("provider '<alias>' resolved to a non-string name")`
unless the value is a non-empty string**; it then writes the string into
`RuntimeScena.provider_config`. `tests/test_hitl_3_batch_i_runtime_hydration.py:159-168`
asserts `scena.provider_config == {"llm": "openai-gpt4", "search": "google"}`
and `providers["llm"].provider_name == "openai-gpt4"`. Downstream,
`ProviderContext.provider_config` / `ProviderExecutionRuntime` read these
entries. **The live hydration contract is alias → backend-name string.** The
map-form corpus is parse-only today — no test hydrates a map-form provider
entry (a map value would fail hydration).

> **OUTCOME (2026-09-25, R-C):** the runtime constraint above is superseded
> by the R-C hybrid contract — `_hydrate_providers` now accepts the canonical
> map form (`provider` key required, residual keys → instance config) while
> retaining the legacy string pathway (hydration-boundary only, pinned by
> `tests/test_hitl_3_batch_m_provider_contract.py`). All **PARSE FAIL** corpus
> rows were modernised to canonical Map form (M-S2):
> `tests/fixtures/persona/test_inheritance.chord:10,37`,
> `tests/test_h3_inheritance.py:24-26,41-44`,
> `tests/test_hitl_3_batch_i_{execution_envelope:46-50, runtime_cli:44-48,
> runtime_hydration:45-49, runtime_validation:45-49}.py`,
> `tests/test_hitl_3_batch_k_runtime_hydration.py:209-213`,
> `scripts/dev-utilities/run_test.py:21-23,38-41`.
> **Discovered vector for M.2:** the live examples
> `examples/chord/{provider,mcp,replay_inspection}.chord` author scena-scope
> map-form providers with a `provider_id` key (not `provider`) — parse-legal,
> but hydration-invalid both before and after row-12 (map values were never
> hydratable); their key convention is an M.2 provider-surface unification
> input, not an M.1 blocker.

### 6.3 Post-mutation verification record (2026-09-25)

Executed after the emitter/EBNF mutations + rebuild, per §13.3 order:

1. **Mechanical builder fixes** (`chord/parser/ast.py`, required by
   rule narrowing — not governance): `visitIdentityField` and
   `visitScenaProvidersBlock` switched from `ctx.value()` to `ctx.mapValue()`
   (the only two narrowed rules; scenaInvocationArg / valueList / when-clause
   `.value()` sites intentionally untouched).
2. **chord-sanity `tests/`: 76/77 pass.** Single failure:
   `tests/fixtures/persona/test_inheritance.chord` — `mismatched input near
   '"openai-gpt4"' expected '{', '}'` (row-12 blast radius; log:
   `sanity-post-fix.log`).
3. **U1 harness re-run** (`u1-post-mutation.txt`, 41 cases incl. 3 new):
   every baseline↔post delta maps to a ratified ruling — identity
   str/num/list now fail (R-1); `+5` now passes (C-3); `timeout: 30` kwarg
   now passes (Table-B mapKey); colon-less inputs/outputs/override/models
   now pass (C-1 cluster); `@-1`/`@1e3`/`@1.5e2` now fail (row 2);
   `latest_as_key`/`latest_as_name`/`ident_underscore`/`heredoc_1char`
   unchanged from baseline (no regression). New cases confirm the user's
   duration-timeout ruling: `timeout 30s continue` / `750ms freeze` clauses
   pass; kwarg `timeout: 30s` fails (durations are clause-only —
   `primitiveValue` has no DURATION_LITERAL; kwarg timeouts are numeric or
   string, e.g. `default_timeout: "30s"`). Version AST shapes unchanged.
4. **Only unratified delta = row-12 providers** (str/list now fail). Paused
   under M-S7; see session log §13.5.

### 6.4 Post-R-C verification record (2026-09-25, row-12 closure)

Executed after the R-C implementation (hydration contract + contract test +
corpus modernisation), per session log §13.7:

1. **Contract test:** `tests/test_hitl_3_batch_m_provider_contract.py` —
   **8/8 pass** (Leg A authored map form; Leg B legacy string form at the
   hydration boundary; `to_canonical_dict()` identity across both forms —
   recorded outcome: **intentional canonicalisation to the single internal
   form** `provider_config[alias] = backend_name` with empty instance config;
   residual map keys preserved on the instance config; 4 negative pins:
   authored string form `ChordParseError`, missing `provider` key /
   empty backend name / non-string value → `ProviderHydrationError`).
2. **chord-sanity `tests/`: 77/77** — the §6.3 item-2 fixture failure
   (`test_inheritance.chord`) is resolved by the corpus modernisation.
3. **Targeted suites:** batch-I ×4 (execution_envelope, runtime_cli,
   runtime_hydration, runtime_validation), batch-K runtime_hydration,
   h3_inheritance, golden_ingestion, unit/test_ast, g5_timeout_semantics,
   xm2 parser diagnostics → **158 passed + 14 subtests, 0 failures**.
   Batch-I `provider_config == {"llm": "openai-gpt4", "search": "google"}`
   assertions hold unchanged (map form canonicalises to the same string);
   h3 origins assertions (`providers.llm == "fragment:0"`) unaffected.
4. **U1 harness re-run** (`u1-post-rc.txt`): `providers_str` / `providers_list`
   remain **ratified-FAIL** (parse-illegal at authored scena scope per R-C);
   `providers_map` OK; no delta vs `u1-post-mutation.txt` — R-C required no
   grammar change, so the parser state is unchanged.

---

## 7. Execution order (mapped to SotU §3.9)

1. **Step 1** — re-verify byte-identity of shipped `Chord.g4` vs static
   emitter template (read-only).
2. **Step 2** — retire dead emitters (`scripts/ebnf_to_g4.py`,
   `scripts/generate_chord_g4_from_spec_dynamic.py`,
   `scripts/generate_chord_g4_from_spec.py.backup`): deprecate banner +
   archive/or opt-in env; verify zero imports first.
3. **Step 3** — extend `reconcile_grammar.py`: rule-set diff, alternative
   count/order, colon-policy lint, `mapKey ⊇ ReferencePart` assertion,
   orphan-rule detector, heredoc-tag regex parity, persona freeze tripwire
   (26+12+8 persona rule shapes verbatim). Gate stays in
   `rebuild_chord_parser.sh:62-63`.
4. **Classified mutations, dependency-ordered:**
   - EBNF-only: row 3, row 8, rows 20-22 (interpolation/RawPrefix), row 23
     (prose).
   - G4-only (emitter `grammar_text`): rows 1, 2, 9, 12.
   - Both sides: colon cluster (13, 14, 18, 19), row 15 EBNF extension (post
     G3), row 6 (post C-3), row 4 package (a/b/c).
   - Recommended sequence: row 4 package + row 3 first (unblocks the
     exercised class) → colon cluster → identity (R-1) → lexical/story edits →
     Version/Number last (ambiguity risk).
5. **Step 10** — regeneration + gates: `reconcile_grammar.py --check`
   (extended) → `rebuild_chord_parser.sh` → `generate_ast_model_from_spec.py`;
   ANTLR ambiguity re-checks + `chord-sanity`.
6. **Steps 11-12** — contract tests (`tests/unit/test_ast.py`,
   `tests/test_g5_timeout_semantics.py`,
   `tests/chord/syntax/test_parser_diagnostics_xm2.py`,
   `tests/test_golden_ingestion.py` + `tests/golden/invocations/*`); goldens/
   xm8 ratification only if pinned shapes change.
7. **Validation** — targeted suites only (M-S1): parser/syntax/AST/
   golden-ingestion/timeout; full-suite re-run requested from the user at
   tranche closure (M-S1). Cosmetic rider: `spec/chord.ebnf` trailing-newline
   fix rides along.

**Blast radius:** `spec/chord.ebnf`; `scripts/generate_chord_g4_from_spec.py`
(`grammar_text`); `scripts/reconcile_grammar.py`; regenerated
`chord/grammar/Chord.g4` + `chord/grammar/ast_model_v2.json`; ANTLR-generated
parser outputs; tests per step 11. No commits (M-S4).

---

## 8. Approval & clarification request

Per C-Q6/R-7 (Zed proposes, tech lead approves) and M-S7 (pause-and-ask):

1. **Ratify the classification table (§4)** — or amend any row; the table is
   the mutation authorisation.
2. **Rule on contradictions C-1…C-6 (§2)** — each carries a proposed
   disposition; C-3 (option A/B) and C-5 (EBNF narrowing inside a Spec-Wins
   package) need explicit picks.
3. **Confirm C-7** — the charter's four-parser regeneration line is treated as
   satisfied by the unified stack + gates (session log §13.1).

mid-execution pauses per M-S7; gates (§6) close with results appended here.

**RESOLUTION (2026-09-25 → 2026-09-28):** §4 table ratified with rulings
R-1…R-7 + C-1…C-7 (session log §13.2); row-12 reclassified R-C Hybrid and
closed (session log §13.5–13.7); F-1…F-3 ratified and F-4/F-5 ruled
(2026-09-28, session log §13.10); §6 gates closed (§6.1–6.4); §7 steps 1–7
executed. Guard-infrastructure record: §9 below.

---

## 9. Guard infrastructure record (permanent, 2026-09-28)

Tech-lead ruling (2026-09-28): the reconcile-lint additions are regression
prevention infrastructure, not tranche-only tooling. This section is the
durable guard register; execution evidence lives in session log §13.9–13.10.

### 9.1 Permanent guard set (scripts/reconcile_grammar.py)

| Guard | Function | Policy |
|-------|----------|--------|
| G1 keyword-surface | G4 word literals ≡ EBNF word keywords (104≡104) | PASS required; informational WARN for G4-only punctuation/escape literals |
| G2 persona-freeze | `--pin-persona`: persona family 47/47, families pair 1:1 (`spec/grammar-guards-persona.pin`) | Tripwire: change ⇒ classification + governance review + ratification |
| G3 reserved-words | `--pin-reserved-words`: reservation set 104 (`spec/grammar-guards-reserved-words.pin`) | Tripwire, explicit failure mode: "Reserved-word set changed. Classification required: Spec Wins / Runtime Wins / Historical Artifact. Update m1-drift-classification.md before ratification." |
| G4 mapkey-reference | `mapKey ⊇ ReferencePart` consistency (92≡92 via `['KeyWord']`) | PASS required |
| G5 colon-policy | Colon-bearing G4/EBNF pairs (79 pairs) | **HARD FAIL** after F-5(c) — no allowlist; future mismatch = classification + governance review + ratification |
| G6 orphan-rules | Dead/unreferenced G4 tokens + undefined EBNF refs (190 parser / 122 lexer rules vs 217 EBNF productions) | PASS required |
| G7 heredoc-parity | HEREDOC spans + TagStart/TagChar structural parity + C-4 anchors | PASS required |

Pins are permanent: `spec/grammar-guards-persona.pin` (47/47),
`spec/grammar-guards-reserved-words.pin` (104). No silent evolution.

### 9.2 Tooling-integrity corrections (bring-up, 2026-09-28; not grammar changes)

1. G6/G7 computed failure detail was never printed (`lines += failures`
   fix) — findings are now visible on FAIL.
2. EBNF body masking was dq-only; the spec's single-quoted `'"'` literal
   caused a false `StringChar` orphan. Fixed: single-quote masking chains
   before double-quote, offset-stable.
3. G7 C-4 anchor #3 demanded the literal regex `[A-Z_][A-Z0-9_]+` but row-8
   expresses tag shape structurally with prose "upper/underscore lead";
   anchor re-pointed to the prose; span-parity still enforces the
   semantics structurally.

### 9.3 Guard-affecting rulings

- **F-4** — dead `LT : '<'` token retired (alongside F-2 `SEMICOLON`);
  guard surfaces unchanged, G6 green post-removal.
- **F-5(c)** — six-field optional-colon EBNF catch-up (`assemblyGraphField`,
  `assemblyNodesField`, `assemblyOverridesField`, `nodeArgsField`,
  `nodeProvidersField`, `nodeRoutingField`); G4 untouched; zero known
  colon-policy exceptions remain ⇒ **G5 graduates to HARD FAIL**
  (user-approved; graduation evidence-led: first run produced zero
  unexpected warnings).
- **F-1** — pins untouched (the 92 `KeyWord` words ⊂ the prior 99-word
  `ReservedKeyword` set, so unique word sets are unchanged); G2/G3 stayed
  green through all five mutations.

### 9.4 Closure-evidence pointers

- §8 items resolved: table ratified (session log §13.2), C-1…C-7 ruled,
  C-7 confirmed, row-12 R-C Hybrid (§13.5–13.7), F-1…F-5 ruled and applied
  (§13.10).
- Evidence artifacts (`.fugue/history/HITL-3/Batch-M/`):
  `check-post-f1-f5.txt`, `u1-post-m1-mutations.txt`, `xm8-hash-audit.txt`,
  `xm8-hash-audit-post-repin.txt`, `u4-providers-survey.txt`,
  `sanity-post-fix.log`, parser backup
  `.generated-backup/2026-09-28/104842`.
- Open item for closure review: xm8 lockdown re-pin disposition —
  **RESOLVED 2026-09-28** (ruled XM8 RETAIN · RE-PIN · ADVANCE EPOCH;
  executed via `xm8-repin.py`, epoch `X.M.2` → `HITL-3-BATCH-M`, five
  hashes re-pinned incl. the consequential test-file pin; post-repin
  audit **405/405/0/0** — session log §13.11,
  `xm8-hash-audit-post-repin.txt`).
---

## 10. WS-LE LE-M2 reserved-word growth — `define` (2026-12-21)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01`
(Executor: Zed FM-M7 Fugue-Fast; Authority: figurativelycthulhu).

**G3 finding:** reserved-word set grew 113 → 114 (`define` added; verified by
live pin word count before and after the addition). Classification required by
the G3 guard before ratification.

**Classification: Spec Wins** — an Authority-authorised spec extension in which
the EBNF keyword list (`spec/chord.ebnf` `KeyWord`) and the generated G4 token
set (`DEFINE : 'define' ;`, generator `grammar_text`) moved together through
the single authoritative pipeline (LE-M2 commission §9: canonical EBNF →
generator reconciliation → `reconcile_grammar.py --check` →
`rebuild_chord_parser.sh`, ANTLR 4.13.2). Runtime reality follows the spec;
no reservation drift exists and no previously-valid identifier reliance is
broken by design (the word `define` was previously unreserved only as an
unused-authoring surface; existing `let` semantics are unchanged).

**Scope of the keyword:**
- `DEFINE` joins `mapKey` per the LANG-D14 item-4 parity step (G4 guard).
- `ScenaBindingStmt ::= ("let" | "define") _ Identifier _ "=" _ Expression ;`
  — `let` semantics unchanged; `define` is the LE-M2 immutable
  execution-scoped single-assignment publication.
- `FOR`/`EACH`/`ON`/`ERROR` remain deliberately absent (fail-closed posture,
  COMMISSION-02 6.2; WS-LE LE-M3/LE-M4 reserved).

**Guard evidence:** `reconcile_grammar.py --check` G1–G7 green post-classification
(LE-M2 implementation report D03).

## 11. WS-LE LE-M3 reserved-word growth — `for`/`each`/`in` (2026-12-21)

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01`
(Executor: Zed FM-M7 Fugue-Fast; Authority: figurativelycthulhu).

**G3 finding:** reserved-word set grew 114 → 117 (`for`/`each`/`in` added;
verified by live pin word count before and after the addition; no existing
word removed). Classification required by the G3 guard before ratification.

**Classification: Spec Wins** — an Authority-authorised spec extension in which
the EBNF keyword list (`spec/chord.ebnf` `KeyWord`) and the generated G4 token
set (`FOR`/`EACH`/`IN`, generator `grammar_text`) moved together through the
single authoritative pipeline (LE-M3 commission §19: canonical EBNF →
generator reconciliation → `reconcile_grammar.py --check` →
`rebuild_chord_parser.sh`, ANTLR 4.13.2). Runtime reality follows the spec;
no reservation drift exists and no previously-valid identifier reliance is
broken (the words were previously unreserved only as unused-authoring
surfaces; `let`/`define` semantics are unchanged).

**Scope of the keywords:**
- `FOR`/`EACH`/`IN` join `mapKey` per the LANG-D14 item-4 parity step (G4 guard).
- `ForEachStmt` bounded-iteration grammar row (§11 of the LE-M3 commission):
  `for each <item> [, <ordinal>] in <collection> { ... }` — iteration-local
  immutable binding, deterministic collection order, ceiling enforced.
- This entry supersedes the §10 posture note that `FOR`/`EACH` remain
  deliberately absent: they were reserved for WS-LE LE-M3 and are now admitted
  under the LE-M3 commission. `ON`/`ERROR` remain absent (LE-M4 reserved).

**Guard evidence:** `reconcile_grammar.py --check` G1–G7 green post-classification
(LE-M3 implementation report D07).
