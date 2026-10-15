# Batch M.0.B — Grammar Drift Analysis (EBNF ↔ ANTLR4)

**Batch:** HITL-3 Batch M (Grammar Unification & Cognition Engine Integration)
**Phase:** M.0.B (read-only diagnosis; no grammar/IR/test mutations)
**Date:** 2026-09-25
**Author:** GC (grammar-reconciliation agent)
**Status:** DRAFT for M.1 planning — diagnosis only
**Sibling drafts:** `m0-drafts/C-ir-surface-map.md`

**Provenance note.** All citations are `file:line` relative to the repo root, prefixed
`chorais/` per the path convention. `.wt-prek/`, `.venv*`, `__pycache__`, `graphify-out/`
were ignored (stale/non-authoritative). Nothing outside this file was modified. ANTLR
was not run; no tests were run. Where a claim could not be verified, it is marked
**UNKNOWN**.

**Tool runs performed (all read-only):**
- `shasum -a 256 chorais/spec/chord.ebnf` → `794f82655a7d384782d4e8ab4a8162724bdfab20e9b63b26f130b0524924cc03`
- `python3 scripts/reconcile_grammar.py --check` → **PASS** (131 G4 literals, 104 EBNF word keywords)
- `python3 scripts/reconcile_grammar.py --extract-ebnf` → 104 word-keyword dump
- In-memory comparison of the generator's inline `grammar_text` vs shipped `chord/grammar/Chord.g4` → **byte-identical** (after `__SPEC_HASH__` substitution)
- `git log`/`git cat-file blob` commit archaeology on `spec/chord.ebnf`, `chord/grammar/Chord.g4`
- `git status` on grammar artefacts → clean

---

## 1. Methodology note

### 1.1 What was compared and how

- **Artefacts compared:** `chorais/spec/chord.ebnf` (736 lines, 219 `::=` rules; last
  line carries no trailing newline) against `chorais/chord/grammar/Chord.g4` (1,208
  lines: 194 parser rules + 123 lexer tokens/fragments).
- **Method:** rule-by-rule walk. Every EBNF rule was located in the G4 (name match,
  alternative-count match, alternative-order match, member-set match, optionality/
  repetition match). Then the reverse walk: every G4 parser rule and every G4 lexer
  token not present in the EBNF was catalogued. Drift classes used: **benign**
  (cosmetic/naming), **structural** (different shape/alternatives), **semantic**
  (same shape, different meaning/precedence), **breaking** (one accepts what the
  other rejects; subdivided *exercised* vs *latent* per fixture evidence).
- **Traceability:** `Chord.g4:4` embeds `spec_sha256: 794f8265…` — recomputed hash of
  the current `spec/chord.ebnf` matches exactly, so the shipped G4 is *generated from*
  the current EBNF text (no hash staleness). Note the hash proves provenance of the
  source text, **not** structural equivalence — that gap is what this document fills.
- **Authoritative-surface verification:** the shipped G4 is byte-identical to the
  inline `grammar_text` template in `scripts/generate_chord_g4_from_spec.py` (verified
  in memory, hash-substituted). The runtime parser is ANTLR-generated
  (`chord/parser/ast.py:16-17` imports `generated.ChordLexer`/`ChordParser`), so G4
  drift rows are *behavioral* in production, not theoretical.
- **Scripts read in full:** all eight listed in the brief (§1.3).
- **Supporting evidence:** tests inventory (§4), NATOS sources (§5), Batch-K/L
  session logs (§6), commit archaeology (§6.3).

### 1.2 What tooling exists (capability map)

| Tool | Capability | Gap |
|---|---|---|
| `scripts/reconcile_grammar.py --check` | Two-direction **keyword/token surface** check between inline `grammar_text` and EBNF; hard gate on word-keyword drift (reconcile_grammar.py:9-26, 105-124) | **No structural check** — rule shape, alternative order, colon optionality, member subsets, precedence are invisible to it. Current run: PASS with 1 informational escape literal (`\\`, reconcile_grammar.py:42) |
| `rebuild_chord_parser.sh` | Backup → reconcile (hard gate, rebuild_chord_parser.sh:62-63) → regenerate G4 + AST model (71-72) → ANTLR → artifact-hygiene (83-95) → `chord-sanity tests --summary` (106) | Sanity = parse-only round-trip over `tests/`; does not diff EBNF semantics vs G4 semantics |
| `generate_ast_model_from_spec.py` | EBNF → `ast_model_v2.{json,py}` production schema (358 lines) | Regenerates only the AST-model artefacts; `ast_model_v2.json:6857` carries current `spec_sha256` |
| `reconcile_grammar.py --extract/--extract-ebnf` | Dump G4 literals / EBNF keywords for manual diffing | Manual eyeball only |
| *No tool exists for* | **structural rule-by-rule drift detection** (alternative order, colon-optional vs colon-required, member-set differences, orphaned rules) | M.1 should add one — see §7 step 2 |

### 1.3 Script-by-script roles

| Script | Role | Static or dynamic? | Authoritative? |
|---|---|---|---|
| `scripts/generate_chord_g4_from_spec.py` (1,247 lines) | **The** EBNF→G4 emitter. Embeds the entire G4 as a static raw-string template (`grammar_text`, line 30) and substitutes only `__SPEC_HASH__` (line 1240) before writing `chord/grammar/Chord.g4` (1242). | **Static** — grammar body is hand-maintained inside the script; EBNF is read only to hash it (25-26). Docstring: deterministic, hash-traceable (4-6). | **YES** — this is the authoritative emitter. `reconcile_grammar.py:4-6` declares its inline `grammar_text` the authoritative G4 source; `rebuild_chord_parser.sh:8,71` invokes it. Shipped `Chord.g4` == its template (verified). |
| `scripts/generate_chord_g4_from_spec_dynamic.py` (353 lines) | Dynamic converter: parses EBNF rules at runtime (59-138), mechanically converts `{…}`→`(...)*`, `[…]`→`(...)?`, quotes→literals, punctuation→token names (141-204), writes `Chord.g4` (343). | **Dynamic** (parsed from EBNF at runtime). | **NO** — output would *clobber* the shipped G4 with a materially different grammar: no keyword-token lexer section (lexer_rules = `{}`, line 262), `IGNOREWS` renaming (256-257), different IDENTIFIER (`[a-zA-Z]`-leading, 335), different NUMBER_LITERAL (`[+-]?`, 337). **Diverges from the static generator**; would regress hash consistency and parser behavior if run. Not referenced by `rebuild_chord_parser.sh`. |
| `scripts/ebnf_to_g4.py` (309 lines) | Older naive converter; docstring *claims* "authoritative" (4) but its output (naive `{…}`→`(...)*`, no keyword tokens, inline literals) does not resemble the shipped G4 at all. | Dynamic, mechanical. | **NO** — stale/aspirational; superseded by `generate_chord_g4_from_spec.py`. Kept only as a prototype. |
| `scripts/reconcile_grammar.py` (201 lines) | Read-only checker: extracts single-quoted literals from the generator's inline `grammar_text` (45-83) and word keywords from the EBNF (86-97); two-direction set-difference; word-keyword drift = exit 1 (156-160). Punctuation drift informational (`\\` whitelisted, 42). | Read-only checker. | The **gate** used by the rebuild pipeline. Declares inline `grammar_text` the G4 source of truth (136-137). |
| `scripts/rebuild_chord_parser.sh` (111 lines) | Full parser-stack rebuild: timestamped rollback backup to `.generated-backup/<date>/<time>/` (24-51) → `reconcile_grammar.py --check` hard gate (62-63) → regenerate G4 from static generator (71) → regenerate AST model (72) → ANTLR `-Dlanguage=Python3 -visitor -no-listener` into `chord/parser/generated/` (83) → stray-artifact sweep (86-95) → `chord-sanity tests --summary` round-trip (106). | Pipeline. | **What it rebuilds:** `chord/grammar/Chord.g4`, `chord/parser/generated/ast_model_v2.{json,py}`, ANTLR Python bindings in `chord/parser/generated/`. |
| `scripts/generate_ast_model_from_spec.py` (358 lines) | EBNF → deterministic AST node schema: comment-stripping (35-39), line-based production collection (42-85), tokenizer + recursive-descent EBNF expression parser (88-219), field-spec extraction (222-264), snake_case naming (267-268), emits `ast_model_v2.json` + `ast_model_v2.py` (349-350). | Dynamic (parses EBNF). | Authoritative for AST-model artefacts only; **not** for the G4. EOF-safe flush at line 84 (handles the unterminated final rule — see §2 note on `OverrideEntry`). |
| `scripts/generate_chord_g4_from_spec.py.backup` | Stale backup of the static generator (exists in `scripts/`). Untested against current tree; informational only. | — | NO. |

**Divergence verdict:** the two *generation* scripts (`generate_chord_g4_from_spec.py`
vs `generate_chord_g4_from_spec_dynamic.py`) **diverge materially**. The shipped G4
matches the **static** one exactly; the dynamic one would produce a different grammar
(different lexer, different rule naming, no keyword tokens, `IGNOREWS`). Both
`ebnf_to_g4.py` and `generate_chord_g4_from_spec_dynamic.py` are dead emitters that
would clobber the frozen G4 if invoked — they should be retired or guarded in M.1.

---

## 2. Template C — Grammar Drift Table

Drift types: `benign` / `structural` / `semantic` / `breaking` (suffix
`[exercised]` = a current fixture/test exercises the divergence; `[latent]` = no
current fixture exercises it). "≡" means shape- and alternative-identical.

### 2.0 File-level / lexical layer

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ChordFile | `ChordFile ::= _ { TopLevelDecl _ }` (spec/chord.ebnf:1) | `chordFile : (topLevelDecl)* EOF` (Chord.g4:13-15) | benign | `_` ≡ WS skip | none |
| TopLevelDecl | 11 alternatives (spec/chord.ebnf:3-13) | 11 alternatives, same order (Chord.g4:17-29) | benign | order matters not for disjoint anchors | none |
| Identifier | `Letter { Letter \| Digit \| "_" \| "-" }` — must start with a letter (spec/chord.ebnf:17-19) | `IDENTIFIER : [a-zA-Z_] [a-zA-Z0-9_-]*` — allows leading `_` (Chord.g4:1184) | **breaking [latent]** | G4 accepts `_foo`, EBNF rejects; no fixture relies on it | pick one (recommend EBNF-strict) and note in spec |
| Name / NameWithVersion | `Name ::= Identifier`; `NameWithVersion ::= Name "@" Version` (spec/chord.ebnf:21-23) | `name : IDENTIFIER`; `nameWithVersion : name AT version` (Chord.g4:1060-1066) | benign | identical shape | none |
| Version | `Digit { Digit \| "." Digit } \| "latest"` (spec/chord.ebnf:22) | `NUMBER_LITERAL (DOT NUMBER_LITERAL)* \| 'latest'` (Chord.g4:1072-1074) | **breaking [latent]** | via NUMBER_LITERAL, G4 accepts `foo@-1`, `foo@1e3` (negative/exponent versions); EBNF rejects. EBNF `1.2.3` ≡ G4 `1.2.3` ✓ | constrain G4 version to unsigned int chain, or ratify G4-wider |
| ReservedKeyword | 61 word keywords (spec/chord.ebnf:25-46) | all 61 present as lexer tokens (Chord.g4:1082-1183; true/false/null → BOOLEAN_LITERAL/NULL_LITERAL 1182-1183) | benign (for the 61) | full keyword table in §4.2 | none |
| — G4-only reserved words | *(no EBNF counterpart)* | ~41 additional word tokens (Chord.g4:1087-1180): `extends, expansion, safety, composition, general, custom, entry_stage, outputs, inputs, graph, nodes, overrides, as, description, strategy, barrier, deterministic, all` + 20 field-name tokens (`reasoning_modality` … `io_multiplicity`, `weights`, `signals`, `hooks`, `metadata_requirements`, `metadata_propagation`) | **breaking [latent]** | G4 lexes these as keywords → they cannot be IDENTIFIER anywhere; EBNF `Identifier` (line 17) accepts all of them. E.g. `assemblies: { safety X@1.0 }` (Chord.g4:377-379 requires IDENTIFIER) fails in G4, parses per EBNF. Full table §4.2 | M.1 decision: either add these to EBNF ReservedKeyword (ratify G4 reservation) or soften G4 (contextual keywords). K-gate caveat: touching persona field tokens is a frozen-surface change |
| ReferencePart | `Identifier \| ReservedKeyword` (spec/chord.ebnf:48-49) | **no rule** — folded into `mapKey` (Chord.g4:961-1042) | **breaking [exercised]** | EBNF allows all 61 reserved words as reference segments/map keys; G4 `mapKey` excludes ≥17 of them (`with, timeout, parallel, wait, aggregate, continue, partial, freeze, inheritance, visibility, imports, capabilities, override` + `true/false/null` as BOOLEAN/NULL). Root cause of the L-Q9(c)/L.6 `timeout` collisions (Batch-L log:1181-1183) | M.1: widen `mapKey` to the full EBNF ReferencePart set or narrow EBNF — see §7 step 4 |
| Reference | `ReferencePart { "." ReferencePart }` (spec/chord.ebnf:50) | `mapKey (DOT mapKey)*` (Chord.g4:1068-1070) | **breaking [latent]** | same-shape, member subset: `config.timeout` parses per EBNF, fails in G4 | same as ReferencePart row |
| StringLiteral / StringChar | `'"' StringChar* '"'`; StringChar described in comment (spec/chord.ebnf:52-53) | `STRING_LITERAL : '"' (~["\n\\] \| '\\' .)* '"'` (Chord.g4:1201) | benign | escape semantics live in a comment on the EBNF side; G4 `\`-escape any-char. reconcile_grammar.py whitelists the `\\` literal (reconcile_grammar.py:42) | none |
| NumberLiteral (Sign/Integer/Float/Exponent) | `[Sign] (IntegerLiteral \| FloatLiteral)`; Sign `+/-`; Float requires fraction digits; exponent only on floats (spec/chord.ebnf:55-59) | `NUMBER_LITERAL : '-'? INT ('.' INT)? ([eE] [+-]? INT)?` (Chord.g4:1202) | **breaking [latent]** | G4 **rejects** `+5` (no `+` sign); G4 **accepts** `5e3` (int-exponent) which EBNF rejects; EBNF float `5.0` ≡ G4. Both directions diverge | align: add `+` to G4 or drop Sign from EBNF; decide exponent policy |
| BooleanLiteral / NullLiteral | `"true" \| "false"`; `"null"` (spec/chord.ebnf:61-62) | `BOOLEAN_LITERAL : 'true' \| 'false'`; `NULL_LITERAL : 'null'` (Chord.g4:1182-1183) | benign | | none |
| Comment | `//`-line, `#`-line, `/*…*/` block (spec/chord.ebnf:64-66) | `LINE_COMMENT : ('//' \| '#') ~[\r\n]* -> skip`; `BLOCK_COMMENT : '/*' .*? '*/' -> skip` (Chord.g4:1206-1207) | semantic (edge) | EBNF line-comment consumes the trailing Newline; G4 doesn't (harmless). Block comment: EBNF `{ANY_CHAR}` reads greedy-to-last-`*/` by convention; G4 `.*?` stops at **first** `*/` — differs for sources containing `*/` inside the comment | document EBNF non-greedy intent; no parser change needed |
| Whitespace / `_` | `Whitespace ::= " "…"; _ ::= { Whitespace \| Comment }` (spec/chord.ebnf:68-69) | `WS : [ \t\r\n]+ -> skip` (Chord.g4:1205); `_` dropped by design (ebnf_to_g4.py:230-244) | benign | equivalent | none |
| — G4-only unused tokens | *(none)* | `LT : '<'` (Chord.g4:1187); `SEMICOLON : ';'` (1189) | benign | defined, never referenced by parser rules | optional cleanup in M.1 |

### 2.1 Values

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| Value | `PrimitiveValue \| List \| Map \| ReferenceValue \| StringValue` (spec/chord.ebnf:73-77) | `value : primitiveValue \| valueList \| mapValue \| referenceValue \| stringValue` (Chord.g4:913-919) | benign | identical order; ANTLR ordered-choice resolves the shared `STRING_LITERAL` prefix of primitiveValue/stringValue the same way EBNF ordering intends | none |
| PrimitiveValue | String/Number/Boolean/Null (spec/chord.ebnf:79-82) | (Chord.g4:921-926) | benign | | none |
| ReferenceValue | `Reference` (spec/chord.ebnf:84) | `referenceValue : reference` (Chord.g4:928-930) | benign | member-subset issue tracked at Reference row | — |
| StringValue | `StringLiteral \| InterpolatedString \| Heredoc` (spec/chord.ebnf:86-88) | `stringValue : STRING_LITERAL \| heredoc` (Chord.g4:932-935) | **structural** | G4 drops the `InterpolatedString` alternative; `${…}`/`{{…}}` are absorbed **lexically** into STRING_LITERAL/HEREDOC and post-parsed by the AST builder (evidence: `tests/unit/test_ast.py:289-296` expects structured interpolation nodes from a heredoc) | M.1: decide whether interpolation is lexical (current G4 reality) or structural (current EBNF text); align both; wire or delete the orphan rules (next row) |
| InterpolatedString / Interpolation / FormatSpec | `'"' { StringChar \| Interpolation } '"'`; `"${" _ Reference _ [":" FormatSpec] "}" \| "{{" _ Reference _ "}}"` (spec/chord.ebnf:90-95) | `interpolatedString : STRING_LITERAL` (937-939); `interpolationContent : STRING_LITERAL` (941-943); `interpolation : IDENTIFIER COLON IDENTIFIER` (945-947); `formatSpec : IDENTIFIER` (949-951) | **structural + dead code** | All four G4 rules are **orphaned** (unreachable from `chordFile`; verified by grep — zero references). G4 `interpolation` accepts `foo:bar` — nothing like EBNF's `${ Reference : FormatSpec }` / `{{ Reference }}` | delete the orphans or implement them; M.1 must pick the lexical-interpolation story first |
| List | `"[" _ [ Value { _ "," _ Value } ] _ "]"` (spec/chord.ebnf:97) | `valueList : LBRACKET (value (COMMA value)*)? RBRACKET` (Chord.g4:953-955) | benign | comma mandatory in both | none |
| Map | `"{" _ [ MapEntry { _ ["," _] MapEntry } ] _ "}"` (spec/chord.ebnf:99) | `mapValue : LBRACE (mapEntry (COMMA? mapEntry)*)? RBRACE` (Chord.g4:957-959) | benign | optional separator commas both sides | none |
| MapEntry | 5 alternatives, keys are `Identifier`; alts 1-3 colon optional: `Identifier [":" ] Value`; `Identifier {"." Identifier} [":"] Value`; `Identifier Reference [":"] Value`; `Identifier "->" Identifier`; `Identifier Identifier "->" Identifier` (spec/chord.ebnf:100-104) | `mapEntry : mapKey (COLON)? value \| mapKey (DOT mapKey)+ (COLON)? value \| mapKey reference (COLON)? value \| mapKey ARROW mapKey \| mapKey mapKey ARROW mapKey` (Chord.g4:1044-1050) | **breaking [exercised]** | alt1/4/5 shapes ≡ but key set: EBNF `Identifier` vs G4 `mapKey` (superset incl. keyword tokens — G4 accepts `routing { routing: x }`, EBNF doesn't; G4 **rejects** `args { timeout: 30 }`, EBNF accepts). alt2: EBNF zero-or-more dots vs G4 one-or-more (benign — subsumed by alt1). alt3: `Reference` vs `reference` — subset drift. L.6/L-Q9(c) root cause | §7 step 4 |
| Heredoc | `Heredoc ::= HeredocHeader Newline HeredocBody HeredocTerminator`; `TerminatorId ::= UpperLetter { UpperLetter \| Digit \| "_" }` — 1+ chars, `A-Z` first (spec/chord.ebnf:108-120) | single lexer token `HEREDOC : '<<' [A-Z_][A-Z0-9_]+ '\r'? '\n' (.\|'\r'\|'\n')*? '\r'? '\n' [ \t]* [A-Z_][A-Z0-9_]+` (Chord.g4:1208; parser rule `heredoc : HEREDOC` 1054-1056) | **breaking [latent]** | (a) G4 requires **2+** tag chars; EBNF allows 1 (`<<A`…`A` valid per EBNF, invalid in G4). (b) G4 allows `_`-leading tags; EBNF doesn't. (c) G4 allows `[ \t]*` indent before the terminator and no trailing newline — G4-wider. (d) EBNF `RawPrefix ::= "RAW:"` (spec/chord.ebnf:111) is an **EBNF-internal orphan** (HeredocHeader never references it) and has no G4 counterpart. Diagnostic coverage: `tests/chord/syntax/test_parser_diagnostics_xm2.py:136-143` pins the malformed-lowercase-tag case (both grammars reject) | define tag grammar once (2+ char, `[A-Z_]` first?) and mirror; decide RAW support |
| RawPrefix / Tag | `RawPrefix ::= "RAW:"`; `Tag ::= Identifier` (spec/chord.ebnf:111-112) | absent | **structural (EBNF-side orphan)** | Tag is effectively folded into the HEREDOC token | fold into §7 step 5 heredoc work |

### 2.2 Persona surface — Batch K frozen baseline (M-R1 protected)

Per Batch-K freeze: `HITL-3-BATCH-K-SESSION-LOG.md:2173-2184` ("Persona grammar gate:
Batch K modifications complete and round-trip validated; the gate remains CLOSED").
M-R1 (Batch-M session log:46) reopens it only as a frozen baseline.

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| PersonaCognitionDecl / Body / FieldList | spec/chord.ebnf:124-131 | Chord.g4:33-43 | benign ≡ | frozen ✓ | none (any change = K-gate sign-off) |
| personaCognitionField — 26 alternatives | spec/chord.ebnf:133-159 (Description, Profile, ReasoningModality, CognitivePriorities, WeightingPreferences, Temperament, SignatureHierarchy, Composability, Weights, InheritanceRules, GovernanceBoundaries, InteractionRights, EpistemicOperations, ConsensusBehaviour, AggregationModes, QuantitativeCapabilities, TransformationRules, AuthorityModel, BehaviourModes, Signals, Hooks, Memory, MetadataRequirements, MetadataPropagation, IoSchema, IoMultiplicity) | Chord.g4:45-72 — same 26, same order | **benign ≡ (frozen ✓)** | exact match confirmed per the K baseline | none — any edit needs user sign-off (K Addendum, K log:283-285) |
| DescriptionField | `"description" _ ":" _ StringValue` (spec/chord.ebnf:161) | `DESCRIPTION COLON stringValue` (Chord.g4:74-76) | benign | StringValue ≡ stringValue modulo the interpolation question (§2.1) | none |
| ProfileField / ReasoningModalityField / ProfilePostureField | colon + StringLiteral (spec/chord.ebnf:163, 176-177, 648-649) | `PROFILE COLON STRING_LITERAL` (79-80); `REASONING_MODALITY COLON STRING_LITERAL` (114-116); `POSTURE COLON STRING_LITERAL` (760-762) | benign ≡ | | none |
| UseProfileField | `"use" _ "profile" _ StringLiteral` (spec/chord.ebnf:165) | `USE PROFILE STRING_LITERAL` (Chord.g4:82-84) | benign ≡ | | none |
| CognitivePrioritiesField / SignatureHierarchyField | colon + List (spec/chord.ebnf:179-188) | `COGNITIVE_PRIORITIES COLON valueList` (119-120); `SIGNATURE_HIERARCHY COLON valueList` (130-132) | benign ≡ | | none |
| **IdentityField** | `"identity" _ [":" _] **Map**` (spec/chord.ebnf:167) | `identityField : IDENTITY (COLON)? **value**` (Chord.g4:86-88) | **breaking [latent] — inside the frozen persona surface** | G4 accepts `identity: foo` / `identity: [1,2]` (any value); EBNF requires a Map. All sibling fields use mapValue ≡ Map. This is the **one intra-persona divergence** found in the rule-by-rule K-baseline check | M.1 decision + user sign-off: align EBNF to G4 (`Map`→`Value`) or G4 to EBNF. Do NOT touch outside M.1's ratified step |
| Governance/Behavioral/Lifecycle/Forensics/Ethics/Compatibility/WeightingPreferences/Temperament/Composability/Weights/InheritanceRules/GovernanceBoundaries/InteractionRights/EpistemicOperations/ConsensusBehaviour/AggregationModes/QuantitativeCapabilities/TransformationRules/AuthorityModel/BehaviourModes/Signals/Hooks/Memory/MetadataRequirements/MetadataPropagation/IoSchema/IoMultiplicity/Metadata fields | `[":" _] Map` or `":" List` per field (spec/chord.ebnf:168-243) | `(COLON)? mapValue` / `COLON valueList` per field (Chord.g4:90-212) | benign ≡ | colon-optional convention matches throughout | none |
| PersonaConfigDecl / Body / FieldList / Field — 12 alternatives | spec/chord.ebnf:246-267 (Profile, UseProfile, Identity, Governance, Compatibility, IoMultiplicity, MetadataRequirements, MetadataPropagation, IoSchema, Hooks, Signals, Memory) | Chord.g4:216-241 — same 12, same order | **benign ≡ (frozen ✓)** | contains the IdentityField divergence above via shared rule | see IdentityField row |
| MetadataField placement | defined between persona cognition and persona config (spec/chord.ebnf:241-243); used by Assembly/Profile/Posture field lists | `metadataField` (Chord.g4:194-196); NOT in personaCognitionField/personaConfigField | benign ≡ | metadata is deliberately persona-excluded in both | none |
| PersonaDecl / Body / Section — 8 sections | `cognition, config, inheritance, visibility, imports, uses, overrides, capabilities` in that order (spec/chord.ebnf:271-285) | Chord.g4:245-262 — same 8, same order | **benign ≡ (frozen ✓)** | the unified persona grammar is EBNF≡G4 exact | none |
| PersonaInheritanceBody | `{ { "extends" _ NameWithVersion _ } }` (spec/chord.ebnf:287-288) | `(EXTENDS nameWithVersion)*` (Chord.g4:264-266) | benign ≡ | | none |
| PersonaVisibilityBody | `{ Identifier StringLiteral }` — exactly one pair (spec/chord.ebnf:290-291) | `LBRACE IDENTIFIER STRING_LITERAL RBRACE` (Chord.g4:268-270) | benign ≡ | note: `visibility` body name position rejects G4-only reserved words (covered by §4.2 class) | — |
| PersonaImportsBody | `{ { "persona" NameWithVersion } }` (spec/chord.ebnf:293-294) | `(PERSONA nameWithVersion)*` (272-274) | benign ≡ | | none |
| PersonaUsesBody | `{ { ("cognition" \| "config") NameWithVersion } }` (spec/chord.ebnf:296-297) | `(COGNITION nameWithVersion \| CONFIG nameWithVersion)*` (276-278) | benign ≡ | | none |
| PersonaOverridesBody | `{ { "override" NameWithVersion Map } }` (spec/chord.ebnf:299-300) | `(OVERRIDE nameWithVersion mapValue)*` (280-282) | benign ≡ | | none |
| PersonaCapabilitiesBody | `"{" { "requires" StringLiteral } "}"` (spec/chord.ebnf:302-303) | `LBRACE (REQUIRES STRING_LITERAL)* RBRACE` (Chord.g4:284-286) | **benign ≡ — see fragment note below** | **this is the fragment the brief calls `Cluster ::= "{" { "requires" StringLiteral } "}"`** | none |

**Fragment note (requested by brief).** No rule named `Cluster ::= "{" { "requires"
StringLiteral } "}"` exists in the current EBNF (full read) nor anywhere in its git
history (`git log --all -S 'Cluster ::=' -- spec/chord.ebnf` → empty). The structurally
identical fragment in the live grammar is `PersonaCapabilitiesBody`
(spec/chord.ebnf:302-303) with G4 counterpart `personaCapabilitiesBody`
(Chord.g4:284-286) — **EBNF ≡ G4 exactly** (zero-or-more `requires` + StringLiteral,
no comma separators). Cluster bodies (`clusterCognitionBody`/`clusterConfigBody`)
are Map-based, not requires-lists, in both grammars (Chord.g4:298-304). Verdict:
**no drift on the named fragment**; if the brief intended a chorus-graph cluster
requirements fragment, it is UNKNOWN/absent from all artefacts and should be raised
as a charter clarification in M.1.

### 2.2 Cluster surface (absorbed per M-R2)

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ClusterCognitionDecl / ClusterConfigDecl | `"cluster" ">" ("cognition"\|"config") NameWithVersion Body` (spec/chord.ebnf:307-311) | `CLUSTER GT (COGNITION\|CONFIG) nameWithVersion body` (Chord.g4:290-296) | benign ≡ | | none |
| ClusterCognitionBody / ClusterConfigBody / ClusterFieldList | both bodies use the same ClusterFieldList (spec/chord.ebnf:313-319) | `clusterCognitionBody`/`clusterConfigBody` both → `clusterFieldList` (Chord.g4:298-308) | benign ≡ | | none |
| ClusterField — 30 alternatives | spec/chord.ebnf:321-350 | Chord.g4:310-341 — same 30, same order | benign ≡ | shares IdentityField divergence (via identityField) | see IdentityField row |
| — cluster `requires` fragment | *absent* | *absent* | benign | see fragment note above | none |

### 2.3 Chorus surface

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ChorusDecl / Body / Section — 11 alternatives | spec/chord.ebnf:356-370 | Chord.g4:347-367 — same 11, same order | benign ≡ | | none |
| ChorusAssembliesBlock / List / Entry | `"assemblies" [":"] { Identifier NameWithVersion }` (spec/chord.ebnf:372-379) | `ASSEMBLIES (COLON)? chorusAssembliesList` / `IDENTIFIER nameWithVersion` (Chord.g4:369-379) | benign ≡ | entry name position rejects G4-only reserved words (§4.2) | — |
| ChorusRouting/Providers/Memory/Safety/Execution/Metadata/Governance/Compatibility blocks | `"<kw>" _ [":" _] Map` (spec/chord.ebnf:381-408) | `ROUTING (COLON)? mapValue` etc. (Chord.g4:381-419) | benign ≡ | 8 blocks, all match; `safety` is a G4-only reserved word (§4.2) | — |
| ChorusUsesField / ChorusUseProfileField | spec/chord.ebnf:396-399 | Chord.g4:401-407 | benign ≡ | | none |

### 2.4 Scena surface (incl. stages, transitions, G.3 qualifiers)

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ScenaDecl | `"scena" ">" NameWithVersion ["extends" NameWithVersion] Body` (spec/chord.ebnf:412) | `SCENA GT nameWithVersion (EXTENDS nameWithVersion)? scenaBody` (Chord.g4:423-425) | benign ≡ | | none |
| ScenaBody / ScenaSection — 15 alternatives | spec/chord.ebnf:414-430 | Chord.g4:427-447 — same 15, same order | benign ≡ | | none |
| ScenaStageDecl | `"stage" Identifier [":" TypeAnchor] [Governance] [Qualifier] Body` (spec/chord.ebnf:432) | `STAGE IDENTIFIER (COLON scenaTypeAnchor)? scenaStageGovernance? scenaStageQualifier? scenaStageBody` (Chord.g4:449-451) | benign ≡ | | none |
| ScenaTypeAnchor — 5 alternatives | `tool \| persona \| cluster \| memory \| custom` (spec/chord.ebnf:434) | `TOOL \| PERSONA \| CLUSTER \| MEMORY \| CUSTOM` (Chord.g4:453-459) | benign ≡ (reservations differ — `custom` is a G4-only reserved word, §4.2) | | — |
| ScenaStageGovernance | `"@" Identifier "(" Identifier ")"` (spec/chord.ebnf:436-437) | `AT IDENTIFIER LPAREN IDENTIFIER RPAREN` (Chord.g4:461-463) | benign ≡ | | none |
| ScenaStageQualifier — 5 alternatives | parallel \| wait \| aggregate \| barrier \| deterministic (spec/chord.ebnf:439-444) | same 5, same order (Chord.g4:465-471) | benign ≡ | | none |
| ScenaParallelQualifier | `">" "parallel" (TimeoutClause)? (StrategyQualifier)?` (spec/chord.ebnf:446-447) | `GT PARALLEL (timeoutClause)? (scenaStrategyQualifier)?` (Chord.g4:473-475) | benign ≡ | | none |
| TimeoutClause / TimeoutMode / Duration / TimeUnit | `"timeout" _ Duration _ TimeoutMode`; `Digit+ TimeUnit`; `ms\|s\|m\|h`; `continue\|partial\|freeze` (spec/chord.ebnf:449-455) | `TIMEOUT DURATION_LITERAL timeoutMode` (Chord.g4:477-479); `DURATION_LITERAL : INT ('ms'\|'s'\|'m'\|'h')` (1203) | benign ≡ | Digit+ ≡ INT; lexer longest-match gives `30s` → DURATION_LITERAL over NUMBER_LITERAL | none |
| ScenaStrategy/Barrier/Deterministic/Wait/Aggregate qualifiers | spec/chord.ebnf:457-470 | Chord.g4:487-505 | benign ≡ | `strategy`, `barrier`, `deterministic` are G4-only reserved words (§4.2) | — |
| ScenaStageBody / ScenaStageItem — 4 alternatives | invocation \| transition \| with \| as (spec/chord.ebnf:472-477) | Chord.g4:507-516 — same 4, same order | benign ≡ | | none |
| ScenaAsBlock / AsBody / WithBlock / WithBody | spec/chord.ebnf:479-485 | Chord.g4:518-532 | benign ≡ | `as`, `all` are G4-only reserved words (§4.2) | — |
| ScenaInvocationStmt / Args | `[TypeAnchor] Identifier [Args]`; `"(" [Arg {"," Arg}] ")"` (spec/chord.ebnf:487-491) | `(scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs?`; `LPAREN (arg (COMMA arg)*)? RPAREN` (Chord.g4:534-540) | benign ≡ | | none |
| ScenaInvocationArg | `ReferencePart ":" Value \| Value` (spec/chord.ebnf:493-495) | `mapKey COLON value \| value` (Chord.g4:542-545) | **breaking [exercised]** | kwarg keys: EBNF allows all 61 reserved words; G4 mapKey excludes `timeout` etc. This is the exact root cause recorded in Batch-L: `default_timeout` fixture revert `ChordParseError: no viable alternative near 'timeout'`… `timeout` is absent from the grammar's allowed kwarg-identifier token list` (Batch-L log:1181-1183) | §7 step 4 |
| ScenaTransitionStmt | `goto \| when Value -> \| on_error` (spec/chord.ebnf:497-500) | `GOTO IDENTIFIER \| WHEN value ARROW IDENTIFIER \| ON_ERROR IDENTIFIER` (Chord.g4:547-551) | benign ≡ | | none |
| ScenaResourcesBlock / Category / CategoryName / Entry | ReferencePart-keyed (spec/chord.ebnf:502-512) | mapKey-keyed (Chord.g4:553-567) | **breaking [latent]** | ReferencePart→mapKey member-subset class (dotted keys fine in both; reserved-word keys differ) | §7 step 4 |
| ScenaProvidersBlock / Entry | `ReferencePart ":" **Map**` (spec/chord.ebnf:514-518) | `mapKey COLON **value**` (Chord.g4:569-575) | **breaking [latent]** | G4 accepts `providers: foo` / `providers: [a]` / `providers: ref` after the key; EBNF requires a Map | narrow G4 to mapValue or widen EBNF |
| ScenaMemory / Safety blocks + entries | `ReferencePart ":" Map` (spec/chord.ebnf:520-526) | `mapKey COLON mapValue` (Chord.g4:577-591) | benign ≡ (subset class on keys) | | — |
| ScenaIngressBlock / Entry / Field | spec/chord.ebnf:528-535 | Chord.g4:593-603 | benign ≡ (subset class on keys) | | — |
| ScenaAllow / Deny / ArtifactPattern / PatternValue | `StringLiteral \| List` (spec/chord.ebnf:537-546) | `STRING_LITERAL \| valueList` (Chord.g4:605-620) | benign ≡ | | none |
| ScenaRegistryBlock / Entry | spec/chord.ebnf:548-552 | Chord.g4:622-628 | benign ≡ (subset class on keys) | `registry` reserved in EBNF (line 34) ≡ G4 REGISTRY token | — |
| ScenaRunBlock | `"run" "{" "chorus" ":" NameWithVersion "}"` (spec/chord.ebnf:554) | `RUN LBRACE CHORUS COLON nameWithVersion RBRACE` (Chord.g4:630-632) | benign ≡ | | none |
| ScenaEntryStageField | `"entry_stage" ":" Identifier` (spec/chord.ebnf:556-557) | `ENTRY_STAGE COLON IDENTIFIER` (Chord.g4:634-636) | benign ≡ | `entry_stage` is a G4-only reserved word (lexer ENTRY_STAGE 1110; not in EBNF ReservedKeyword) — §4.2 | — |
| ScenaUsesField / Metadata / Governance / Compatibility | spec/chord.ebnf:559-568 | Chord.g4:638-652 | benign ≡ | | none |

### 2.5 Expansion surface

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ExpansionDecl | `"expansion" _ ">" _ ExpansionCategory _ NameWithVersion _ ExpansionBody` (spec/chord.ebnf:572) | `EXPANSION GT expansionCategory nameWithVersion expansionBody` (Chord.g4:656-658) | benign ≡ | `expansion` is a G4-only reserved word (EXPANSION, Chord.g4:1088) | — |
| ExpansionCategory — 9 alternatives | providers\|memory\|safety\|cognition\|persona\|cluster\|assembly\|composition\|general (spec/chord.ebnf:574-582) | same 9, same order (Chord.g4:660-670) | benign ≡ | `safety`, `composition`, `general` are G4-only reserved words (§4.2) | — |
| ExpansionBody / FieldList / Field | spec/chord.ebnf:584-590 | Chord.g4:672-683 | benign ≡ | | none |
| ExpansionMapField | `ExpansionMapField ::= MapEntry` (spec/chord.ebnf:592-593) | `expansionMapField : mapEntry` (Chord.g4:685-687) | benign ≡ (inherits MapEntry class) | key-set drift (§2.1 MapEntry row) propagates here — counted once at §2.1, not re-counted | §7 step 4 |
| ExpansionUsesField | `"uses" _ [":" _] ExpansionUsesBlock` (spec/chord.ebnf:595-596) | `USES (COLON)? expansionUsesBlock` (Chord.g4:689-691) | benign ≡ | | none |
| ExpansionUsesBlock / ExpansionUseEntry | `{ ExpansionCategory NameWithVersion ["as" Identifier] }` (spec/chord.ebnf:598-602) | `expansionUseEntry : expansionCategory nameWithVersion (AS IDENTIFIER)?` (Chord.g4:693-699) | benign ≡ | `as` is a G4-only reserved word (AS, Chord.g4:1130) and **not** in EBNF ReservedKeyword — alias spelled `as` parses per EBNF, fails in G4 (§4.2 class) | — |

### 2.6 Assembly / Graph / Node surface (incl. shared field rules)

Shared field rules (used by assembly, profile, posture, node surfaces; already cited at
§2.2 persona rows): `DescriptionField` (spec/chord.ebnf:161 ≡ Chord.g4:74-76),
`ProfileField` (163 ≡ 77-79), `UseProfileField` (165 ≡ 82-84), `IdentityField`
(167 ≡ 86-88 — **the frozen-surface Map→value divergence, counted once at §2.2**),
`GovernanceField` (168 ≡ 90-92), `BehavioralField` (169 ≡ 94-96), `LifecycleField`
(170 ≡ 98-100), `ForensicsField` (171 ≡ 102-104), `EthicsField` (172 ≡ 106-108),
`CompatibilityField` (173-174 ≡ 110-112), `SignalsField` (spec/chord.ebnf:225 ≡
Chord.g4:182-184), `HooksField` (227 ≡ 186-188), `MemoryField` (229 ≡ 190-192),
`MetadataField` (242-243 ≡ 194-196). All ≡ except IdentityField.

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| AssemblyDecl | `"assembly" NameWithVersion ["extends" NameWithVersion] Body` (spec/chord.ebnf:606) | `ASSEMBLY nameWithVersion (EXTENDS nameWithVersion)? assemblyBody` (Chord.g4:703-705) | benign ≡ | `extends` is G4-only reserved (EXTENDS, 1087) | — |
| AssemblyField — 16 alternatives | spec/chord.ebnf:613-628 | Chord.g4:715-732 — same 16, same order | benign ≡ | shared rules per the preamble above | — |
| AssemblyInputsField | `"inputs" _ Map` — **no colon production** (spec/chord.ebnf:677-678) | `INPUTS COLON mapValue` — **colon mandatory** (Chord.g4:802-804) | **breaking [latent]** | G4 rejects `inputs {…}` (EBNF-legal); EBNF rejects `inputs: {…}` (G4-required). Fixture scan found no colon-less usage → latent | §7 step 3 (colon policy) |
| AssemblyOutputsField | `("output" \| "outputs") _ Map` — no colon (spec/chord.ebnf:680-681) | `(OUTPUT \| OUTPUTS) COLON mapValue` (Chord.g4:806-808) | **breaking [latent]** | same class as inputs row | §7 step 3 |
| AssemblyUsesField / UsesBlock / UsesEntry | `"uses" _ [":" _] UsesBlock`; `("persona"\|"cluster") NameWithVersion "as" Identifier` (spec/chord.ebnf:683-688) | `USES (COLON)? usesBlock`; `(PERSONA\|CLUSTER) nameWithVersion AS IDENTIFIER` (Chord.g4:810-820) | benign ≡ | `as` reservation note (§4.2) | — |
| AssemblyGraphField / GraphBlock | `"graph" _ GraphBlock`; block = `{ { (NodeDecl \| GraphEdge \| GraphDirective) _ } }` (spec/chord.ebnf:690-693) | `GRAPH (COLON)? graphBlock`; `LBRACE (nodeDecl \| graphEdge \| graphDirective)* RBRACE` (Chord.g4:822-828) | benign (G4-wider colon) | EBNF has no colon; G4 makes it optional — accepts a superset | — |
| GraphEdge | `ReferencePart "->" ReferencePart` (spec/chord.ebnf:694) | `(mapKey \| nameWithVersion) ARROW (mapKey \| nameWithVersion)` (Chord.g4:830-832) | **breaking [latent]** | two drifts: G4 **adds** `name@version` edges (EBNF-wider); G4 **narrows** endpoints to mapKey (loses the 16 reserved words, §4.2). EBNF rejects `Main@1.0 -> Sub`; G4 rejects `timeout -> retry` | §7 step 4/6 |
| GraphDirective | `ReferencePart _ [Reference _] Map` (spec/chord.ebnf:695) | `mapKey reference? mapValue` (Chord.g4:834-836) | **breaking [latent]** | key narrowed ReferencePart→mapKey (subset class); value widened Map→mapValue (G4-wider) | §7 step 4 |
| AssemblyNodesField / NodesBlock / NodeDecl | spec/chord.ebnf:697-702 | Chord.g4:838-848 — benign G4-wider colon on `nodes`; NodeDecl ≡ exact (`NODE IDENTIFIER USING (nameWithVersion \| IDENTIFIER) nodeBody`, 846-848) | benign ≡ | | none |
| NodeField — 9 alternatives | args\|routing\|providers\|models\|execution\|memory\|GenericBlock\|Hooks\|Signals (spec/chord.ebnf:708-716) | same 9, same order (Chord.g4:858-868) | benign ≡ | | — |
| GenericBlockField | `ReferencePart _ Map` (spec/chord.ebnf:718-719) | `mapKey mapValue` (Chord.g4:870-872) | **breaking [latent]** | same dual drift as GraphDirective: key subset + value wider | §7 step 4 |
| NodeArgsField / NodeRoutingField / NodeProvidersField | `"args"\|"routing"\|"providers" _ Map` — no colon (spec/chord.ebnf:721-724) | `ARGS (COLON)? mapValue` etc. (Chord.g4:874-884) | benign (G4-wider colon) | | — |
| NodeModelsField / NodeExecutionField / NodeMemoryField | `"models"\|"execution"\|"memory" _ Map` — no colon (spec/chord.ebnf:725-728) | `MODELS COLON mapValue` / `EXECUTION COLON mapValue` / `MEMORY COLON mapValue` (Chord.g4:886-896) | **breaking [latent]** (×3, one row per brief; counted as 3) | G4 requires colon; EBNF has no colon production. No fixture uses colon-less node fields (verified: `analyst.chord:193` and `assembly_full_test.chord:22` `memory{` are persona-/assembly-level optional-colon rules, not node-level) | §7 step 3 |
| AssemblyOverridesField / OverridesBlock | `"overrides" _ OverridesBlock` (spec/chord.ebnf:730-733) | `OVERRIDES (COLON)? overridesBlock` (Chord.g4:898-904) | benign (G4-wider colon) | | — |
| OverrideEntry | alt1 `NameWithVersion _ Map`; alt2 `("persona"\|"cluster") Identifier _ Map` (spec/chord.ebnf:735-736; file ends without trailing newline) | `nameWithVersion COLON mapValue \| (PERSONA \| CLUSTER) IDENTIFIER mapValue` (Chord.g4:906-909) | **breaking [exercised]** (alt1) / benign ≡ (alt2) | alt1: G4 **requires** colon, EBNF has none — and the shipped fixture uses the colon form: `overrides { Writer@1.2: { … } }` (tests/unit/test_ast.py:320). EBNF is out of sync with the tested G4 reality. alt2 ≡ exact | §7 step 3 (add `[":"]` to EBNF alt1) |

### 2.7 Profile / Posture surface

| Construct | EBNF Definition | G4 Definition | Drift Type | Notes | Reconciliation Path |
|---|---|---|---|---|---|
| ProfileDecl / Body / FieldList | spec/chord.ebnf:632-636 | Chord.g4:736-746 | benign ≡ | | none |
| ProfileFieldDecl — 9 alternatives | ProfilePosture, Identity, Governance, Behavioral, Lifecycle, Forensics, Ethics, Compatibility, Metadata (spec/chord.ebnf:638-646) | same 9, same order (Chord.g4:748-758) | benign ≡ | shares IdentityField divergence (§2.2) | see IdentityField row |
| ProfilePostureField | `"posture" _ ":" _ StringLiteral` (spec/chord.ebnf:648-649) | `POSTURE COLON STRING_LITERAL` (Chord.g4:760-762) | benign ≡ | colon required in both | none |
| PostureDecl / Body / FieldList | spec/chord.ebnf:653-657 | Chord.g4:766-776 | benign ≡ | | none |
| PostureFieldDecl — 5 alternatives | requires, forbids, defaults, compatibility, metadata (spec/chord.ebnf:659-663) | same 5, same order (Chord.g4:778-784) | benign ≡ | | — |
| PostureRequires/Forbids/Defaults/Compatibility fields | `"kw" _ [":" _] Map` — colon optional, Map (spec/chord.ebnf:665-675) | `REQUIRES (COLON)? mapValue` etc. (Chord.g4:786-800) | benign ≡ | colon convention ≡ (`[":"]` ↔ `(COLON)?`); `mapValue` ≡ `Map` shape (Chord.g4:957-959) so no width drift here | none |
| — posture `defaults` + Batch-H hook | `"defaults" _ [":" _] Map` (spec/chord.ebnf:671-672) | `DEFAULTS (COLON)? mapValue` (Chord.g4:794-796); DEFAULTS token (1144) | benign ≡ | H.2 DefaultsRegistry consumes this at IR level, not grammar level — see §6.1 | none |

---

## 3. Precedence mismatch analysis

**3.0 No operator grammar exists.** Neither grammar defines arithmetic, comparison,
logical, or pipe (`|`) operator layers — there is no expression-precedence ladder to
reconcile. The only operator-like tokens in either grammar are `ARROW` (`->`, map
edges), `AT` (`@`, name@version binding), `COLON`, `DOT`, `COMMA`
(spec/chord.ebnf:100-104; Chord.g4:1044-1050, 1188-1193). Pipe filters (`|`) do not
exist in either grammar. **UNKNOWN → confirmed absent**: a grep of both artefacts
found no operator tokens beyond the structural ones above. Precedence-relevant
surface therefore reduces to (a) alternative ordering in recursive rules, (b) lexer
longest-match/keyword priority, (c) heredoc termination, (d) interpolation absorption.

| # | Construct | EBNF order | G4 order | Verdict |
|---|---|---|---|---|
| 1 | `Value` alternatives | Primitive \| List \| Map \| Reference \| String (spec/chord.ebnf:73-77) | primitive \| list \| map \| reference \| string (Chord.g4:913-919) | ≡ identical; ordered-choice resolves the shared `STRING_LITERAL` prefix of Primitive/String identically. No mismatch |
| 2 | `mapEntry` alternatives | 5 alts, key-prefix ordering (spec/chord.ebnf:100-104) | 5 alts, same order (Chord.g4:1044-1050) | **prefix ambiguity, resolved identically**: alt1 (`key [:] value`) is a prefix of alts 2/3/5. ANTLR ALL(*) and EBNF ordered-choice both pick the first viable alternative — e.g. `a.b: v` → alt2 (alt1's `value` cannot start with `.`), `a b -> c` → alt5. **Any regeneration must preserve alternative order** (semantic drift risk, not a current mismatch) |
| 3 | ScenaStageItem | invocation \| transition \| with \| as (spec/chord.ebnf:472-477) | same (Chord.g4:507-516) | ≡; first tokens disjoint (TypeAnchor/Identifier vs GOTO/WHEN/ON_ERROR vs WITH vs AS) |
| 4 | graphBlock members | nodeDecl \| graphEdge \| graphDirective (spec/chord.ebnf:693) | same order (Chord.g4:826-828) | ≡; `a -> b` selects graphEdge (directive needs a value-start token after the key), `a {…}` selects graphDirective; `NODE` anchor selects nodeDecl. Ordered-choice equivalent in both |
| 5 | Keyword-vs-identifier lexing | ReservedKeyword is a *sibling* of Identifier; nothing forbids reserved spellings from matching Identifier (spec/chord.ebnf:17, 25-46) — EBNF-as-written is ambiguous there | keyword tokens (Chord.g4:1082-1180) all precede `IDENTIFIER` (1184) → keyword wins by declared-first priority at equal length | **structural difference in how reservation is enforced** — see §4.2/§4.3. EBNF reserves by rule context; G4 reserves globally at the lexer |
| 6 | `DURATION_LITERAL` vs `NUMBER_LITERAL` | `Duration ::= Digit+ TimeUnit`; `ms\|s\|m\|h` (spec/chord.ebnf:452-453) | `DURATION_LITERAL : INT ('ms'\|'s'\|'m'\|'h')` after NUMBER_LITERAL (Chord.g4:1202-1203) | ≡ via longest-match: `30s` → DURATION (3 chars beats 2); bare `30` → NUMBER. `timeout 30s continue` fixtures (tests/test_g5_timeout_semantics.py:74-119) confirm behavior |
| 7 | `entry_stage` vs `stage`; `outputs` vs `output` | both are contextual literals in EBNF (spec/chord.ebnf:556-557, 681); **neither `entry_stage` nor `outputs` is EBNF-reserved**, so they are legal Identifiers elsewhere | `ENTRY_STAGE` (1110) precedes `STAGE` (1111); `OUTPUTS` (1118) precedes `OUTPUT` (1117) — longest match wins, plus both become globally reserved | benign for the declared positions; part of the G4-only reservation class (§4.2) |
| 8 | Heredoc terminator | first body line equal to TerminatorId alone ends the body (spec/chord.ebnf:116-120) | `HEREDOC` uses lazy `.*?` up to the **first** `'\n' [ \t]* TAG` (Chord.g4:1208) | ≡ semantics (first terminator wins). Tag-shape drift itself is §2.1 |
| 9 | Interpolation `${…}` / `{{…}}` | structurally inside `InterpolatedString` (spec/chord.ebnf:90-95) | lexically absorbed into `STRING_LITERAL`/`HEREDOC` (Chord.g4:1201, 1208); orphan rules 937-951 unreachable | **semantic**: EBNF text promises grammar-level interpolation; G4 delivers opaque strings post-processed by the AST builder (evidence: tests/unit/test_ast.py:289-296). Where runtime interpolation is applied outside the parser: **UNKNOWN** (out of grammar scope; flagged for C-ir-surface-map) |
| 10 | name@version binding | `Name "@" Version`; Version = digit-chain \| latest (spec/chord.ebnf:21-23) | `name AT version`; `version : NUMBER_LITERAL (DOT NUMBER_LITERAL)* \| 'latest'` (Chord.g4:1060-1074) | ≡ ordering (`@` binds the full dotted version chain, incl. `1.2.3` both sides). Width drift only via NUMBER_LITERAL sign/exponent (§2.0 Version row). Note: `latest` is an implicit G4 token via the parser literal (1073) — likely reserved in G4 name positions; EBNF allows `latest` as an Identifier. Behavioral priority of implicit literals not verifiable without running ANTLR — flagged UNKNOWN-level risk in §4.3 |

**Colon-policy classes (summary).** EBNF uses three conventions — colon required
(`DescriptionField`, ebnf:161; `ProfilePostureField`, 648-649), colon optional
(`IdentityField` family, 167-174; posture fields, 665-675; `uses`, 596/683-684),
**no colon production** (assembly `inputs`/`output(s)` 677-681; node
`args`/`routing`/`providers`/`models`/`execution`/`memory` 721-728; `OverrideEntry`
alt1 735). G4 normalizes to `(COLON)?` for most (874-884, 898-900, 822-824, 838-840)
but hard-requires `COLON` for exactly the fields where EBNF has no colon at all
(802-808, 886-896) plus `overrideEntry` alt1 (907). That inversion — G4 mandatory
where EBNF forbids, G4 optional where EBNF is silent — is the single largest breaking
cluster in the drift table.

---

## 4. Inline grammar fixtures & keyword collisions

### 4.1 Inline grammar-fixture inventory

No test embeds EBNF (`::=`) or G4 (`grammar Chord`, `lexer grammar`, `parser grammar`)
source — verified by repo-wide grep over `chorais/tests/` (zero hits). All inline
grammar *fragments* are chord source fixtures fed to the real parser. Files calling
`parse_chord_text`: **22 test files** (inventory run recorded in §1.1).

| Fixture site | Content | Relevance |
|---|---|---|
| `tests/unit/test_ast.py:57-145` | minimal chorus / scena / expansion / persona fixtures | baseline parse coverage for TopLevelDecl surfaces |
| `tests/unit/test_ast.py:183, 214` | `execution: { step_limit 30 }` + assertion | **L.6 record**: the former inline-`timeout` kwarg was renamed `step_limit` test-side (Batch-L log:1350, item carried from Batch-K log:2164). Grep confirms **no `timeout` token remains anywhere in `test_ast.py`** — the brief's premise ("test_ast.py carries an inline-`timeout` grammar fixture") is **stale** |
| `tests/unit/test_ast.py:286-296` | heredoc with `${…}` interpolation inside the body | evidence that interpolation is post-lexical (AST-builder), not grammar-level (§2.1 StringValue row, §3 row 9) |
| `tests/unit/test_ast.py:318-329` (esp. :320) | `overrides { Writer@1.2: { … } }` — **colon form** | the only fixture exercising `overrideEntry` alt1; pins G4's required colon against EBNF's colon-less alt1 (§2.6 OverrideEntry row) |
| `tests/test_g5_timeout_semantics.py:74-119` | three scena-stage fixtures: `stage W > parallel timeout 30s continue\|partial\|freeze` | `timeout` in its **reserved position** (TimeoutClause) — legal in both grammars; these are the only inline-`timeout` fixtures in the tree; further timeout fixtures at :288-349, :359+ |
| `tests/chord/syntax/test_parser_diagnostics_xm2.py:128-133` | `scena Broken@1.0.0 {` | asserts parse error — the malformation is the missing `>` after `scena`, **not** the 3-segment version (both grammars accept `@1.0.0`) |
| `tests/chord/syntax/test_parser_diagnostics_xm2.py:135-143` | `metadata: { note: <<bad … bad }` | malformed-heredoc diagnostic: lowercase tag rejected by HEREDOC lexer shape (Chord.g4:1208) — keeps the §2.1 tag-drift repair honest if tags are ever loosened |
| `tests/golden/invocations/input.chord:16` | `tool call_api(url: "…", default_timeout: 30)` | **L-Q9(c) ratified ingestion golden** (canonical hash `b2aec57a…`, Batch-L log:1211, carried at 1421). `default_timeout` lexes as IDENTIFIER → valid `mapKey`. The reverted `timeout: 30` form does **not** parse (Batch-L log:1181-1184) — the golden is pinned to the mapKey-subset reality |

**Verification of Batch-L's "resolved test-side" claim:** confirmed — no fixture now
uses `timeout` in a kwarg/identifier position; `timeout` survives only in its legal
reserved position (test_g5_timeout_semantics.py:74-119 et seq.). The *grammar-side*
collision remains latent in every kwarg/map-key rule (§2.1 MapEntry, §2.4
ScenaInvocationArg) — test-side resolution, not grammar-side.

### 4.2 Reserved-keyword tables

**Table A — EBNF `ReservedKeyword` (61) ↔ G4 lexer tokens.** All 61 are present in
the G4 (✓ verified against Chord.g4:1082-1183; `true/false/null` →
BOOLEAN/NULL_LITERAL, 1182-1183). Grouped by EBNF source line; `mapKey` column =
usable as G4 map/directive/reference key (set membership from Chord.g4:961-1042).

| EBNF ln | Keywords | G4 tokens (ln) | in mapKey? |
|---|---|---|---|
| 25 | persona, cluster, assembly, chorus, scena | PERSONA 1082, CLUSTER 1083, ASSEMBLY 1084, CHORUS 1085, SCENA 1086 | ✓ all |
| 26 | stage, tool, goto, when, on_error | STAGE 1111, TOOL 1112, GOTO 1114, WHEN 1115, ON_ERROR 1116 | ✓ all |
| 27 | cognition, config | COGNITION 1089, CONFIG 1090 | ✓ all |
| 28 | node, using, args | NODE 1094, USING 1095, ARGS 1096 | ✓ all |
| 29 | assemblies | ASSEMBLIES 1097 | ✓ |
| 30 | routing, providers, models | ROUTING 1098, PROVIDERS 1099, MODELS 1100 | ✓ all |
| 31 | execution, memory, phases | EXECUTION 1101, MEMORY 1102, PHASES 1103 | ✓ all |
| 32 | resources, ingress | RESOURCES 1104, INGRESS 1105 | ✓ all |
| 33 | allow, deny | ALLOW 1106, DENY 1107 | ✓ all |
| 34 | registry, run | REGISTRY 1108, RUN 1109 | ✓ all |
| 35 | output, return | OUTPUT 1117, RETURN 1119 | ✓ all |
| 36 | true, false, null | BOOLEAN_LITERAL 1182 / NULL_LITERAL 1183 | ✗ all (lexical literals, not key-tokens) |
| 37 | metadata | METADATA 1178 | ✓ |
| 38 | profile, posture | PROFILE 1132, POSTURE 1133 | ✓ all |
| 39 | use, uses | USE 1134, USES 1121 | ✓ all |
| 40 | identity, governance, behavioral | IDENTITY 1135, GOVERNANCE 1136, BEHAVIORAL 1137 | ✓ all |
| 41 | lifecycle, forensics, ethics, compatibility | LIFECYCLE 1138, FORENSICS 1139, ETHICS 1140, COMPATIBILITY 1141 | ✓ all |
| 42 | requires, forbids, defaults | REQUIRES 1142, FORBIDS 1143, DEFAULTS 1144 | ✓ all |
| 43 | parallel, wait, aggregate, with | PARALLEL 1145, WAIT 1146, AGGREGATE 1147, WITH 1151 | ✗ all |
| 44 | timeout, continue, partial, freeze | TIMEOUT 1153, CONTINUE 1154, PARTIAL 1155, FREEZE 1156 | ✗ all |
| 45 | inheritance, visibility, imports, capabilities | INHERITANCE 1125, VISIBILITY 1126, IMPORTS 1127, CAPABILITIES 1128 | ✗ all |
| 46 | override | OVERRIDE 1129 | ✗ |

**Table B — the mapKey exclusion set (exact: 16).** These EBNF-reserved words are
valid `ReferencePart` members (spec/chord.ebnf:48-49) and valid `Identifier`-spelled
map keys under EBNF-as-written, but **absent from G4 `mapKey`** (Chord.g4:961-1042):
`timeout, with, parallel, wait, aggregate, continue, partial, freeze, inheritance,
visibility, imports, capabilities, override` (word tokens exist but unused in
mapKey) + `true, false, null` (lex as BOOLEAN/NULL_LITERAL, cannot be keys).
This is the collision class behind the L.6/L-Q9(c) `timeout` failures
(Batch-L log:1181-1184). *(Earlier working notes said "≥17"; the exact count from the
token-by-token check above is 16.)*

**Table C — G4-only reserved words (exact: 41).** All lex as keywords in G4 (cannot
be `IDENTIFIER` anywhere) but are **not** EBNF-reserved, so EBNF `Identifier`
(spec/chord.ebnf:17) accepts them:

| Class | Words (G4 token ln) |
|---|---|
| Structural / positional (18) | `extends` 1087, `expansion` 1088, `safety` 1091, `composition` 1092, `general` 1093, `entry_stage` 1110, `custom` 1113, `outputs` 1118, `inputs` 1120, `graph` 1122, `nodes` 1123, `overrides` 1124, `as` 1130, `description` 1131, `strategy` 1148, `barrier` 1149, `deterministic` 1150, `all` 1152 |
| Persona/cognition field names (23) | `reasoning_modality` 1157, `cognitive_priorities` 1158, `weighting_preferences` 1159, `temperament` 1160, `signature_hierarchy` 1161, `composability` 1162, `weights` 1163, `inheritance_rules` 1164, `governance_boundaries` 1165, `interaction_rights` 1166, `epistemic_operations` 1167, `consensus_behaviour` 1168, `aggregation_modes` 1169, `quantitative_capabilities` 1170, `transformation_rules` 1171, `authority_model` 1172, `behaviour_modes` 1173, `signals` 1174, `hooks` 1175, `metadata_requirements` 1176, `metadata_propagation` 1177, `io_schema` 1179, `io_multiplicity` 1180 (METADATA 1178 is EBNF-reserved and excluded) |

**Lexer fragment/literal mismatches** (beyond §2.0 rows): `STRING_LITERAL` G4
`~["\n\\]` vs EBNF comment-described `StringChar` (spec/chord.ebnf:52-53) — benign
(escape policy only in an EBNF comment); `HEREDOC` tag shape — §2.1; G4 implicit
literal `'latest'` (Chord.g4:1073) has no EBNF reservation — see §4.3.

### 4.3 Remaining keyword-collision risks

1. **Kwarg / map-key positions** (`mapEntry`, `ScenaInvocationArg`, `ScenaResources`,
   `ScenaIngress`, `ScenaRegistry`, `graphDirective`, `GenericBlockField`): any of
   the 16 Table-B words as a key fails in G4. `timeout` is the exercised case
   (Batch-L log:1181-1183); the other 15 are latent.
2. **Identifier/alias positions**: all 41 Table-C words fail in G4 name/alias
   positions that EBNF accepts as `Identifier` — e.g. chorus assembly aliases
   (Chord.g4:377-379), uses-entry aliases (818-820), expansion aliases (693-699),
   node names (846-848), stage names (449-451), invocation targets (534-540),
   `visibility` body name (268-270), `scenaTypeAnchor` value `custom` (453-459).
3. **`latest`** (Chord.g4:1073, implicit parser literal): likely reserved in G4
   name positions via implicit-token priority; legal `Identifier` per EBNF. The
   behavioral consequence could not be verified without running ANTLR — **UNKNOWN**,
   flagged for an M.1 lexer check.
4. **Currently-safe fixture identifiers** (`step_limit`, `default_timeout`, `url`,
   `note`) are unreserved — no active fixture collision remains. Any *new* fixture
   using a Table-B/C word in a name position would re-open the collision class.
5. EBNF-as-written ambiguity: `ReservedKeyword` never excludes reserved spellings
   from `Identifier` (spec/chord.ebnf:17 vs 25-46) — EBNF arguably accepts *all 61*
   reserved words as bare identifiers/keys wherever `Identifier` is the rule. G4
   accepts none of them outside `mapKey`'s whitelist. This asymmetry is the root
   formal cause of the whole breaking class (see §3 row 5).

---

## 5. NATOS envelope grammar fragments

**Verdict: no grammar surface, therefore no EBNF↔G4 drift possible.**

- `chorais/spec/` contains only the chord EBNF; `chorais/chord/grammar/` contains
  only `Chord.g4` (directory listings, §1.1). A grep of `chorais/natos/` for grammar
  artefacts (`.ebnf`, `.g4`, ANTLR imports, `spec/` references) found **zero** hits.
- Envelope shape is enforced by dataclasses/enums/JSON, not a grammar:
  `chord/natos/natos_envelope.py:1-15` (enum + dataclass definitions), `:113-120`
  (fragment/validation logic); `chord/natos/payload_routing.py:46-119`
  (size-threshold → Abyss routing decision — plain Python branch, not a grammar);
  `chord/natos/versioning_enforcement.py:28-40` (integer-constraint enforcement).
- Payload parsing/rejection is schema/dataclass-driven JSON validation, not
  tokenization: no lexer, no parser rules, no keyword surface exists to drift.
- **M-R1 names "Envelope grammar" as a Batch-M surface** (Batch-M session log:46).
  Since no envelope grammar artefact exists today, any M.1 "envelope grammar" work
  would be **new surface creation** (gated by M-R3's "new entities only when M.0
  analysis identifies a gap" — Batch-M log:48), **not** reconciliation of drifted
  EBNF↔G4 rules. This draft records that finding; the design choice belongs to the
  M.1 charter discussion, not to grammar reconciliation.

---

## 6. Batch-H / post-K/L drift check

### 6.1 Batch-H DefaultsRegistry (H.2)

- Registry: `chord/defaults.py:182` (`DefaultsRegistry`).
- IR hooks (production, not grammar): `chord/pipeline/assembly_lowering.py:44`
  (injected_keys, H.2 record), `:92` (defaults_applied).
- Grammar side: the only defaults surface is `postureDefaultsField`
  (spec/chord.ebnf:671-672 ≡ Chord.g4:794-796 + `DEFAULTS` token, 1144) — **≡ exact**.
  Defaults are injected at IR/lowering level; no grammar rule, keyword, or AST-model
  node was added by H.2. **No H-driven grammar or IR-hook drift.**

### 6.2 Batch-K persona freeze (rule-by-rule re-verification)

- Freeze ruling: persona grammar gate CLOSED
  (`HITL-3-BATCH-K-SESSION-LOG.md:2173-2175`; Batch K CLOSED at 2184); the
  `test_ast.py` inline-`timeout` item was explicitly carried to the successor as
  L.5b (K log:2164).
- Re-verification (this pass): all persona rules compared EBNF↔G4 with extra care —
  PersonaCognition (26 fields, spec/chord.ebnf:133-159 ≡ Chord.g4:45-72),
  PersonaConfig (12 fields, ebnf:246-267 ≡ g4:216-241), PersonaDecl 8 sections
  (ebnf:271-285 ≡ g4:245-262), all bodies (Inheritance/Visibility/Imports/Uses/
  Overrides/Capabilities, ebnf:287-303 ≡ g4:264-286). Result: **EBNF ≡ G4 exactly
  across the frozen baseline, with the single exception of `identityField`**
  (`Map` vs `value`, ebnf:167 vs g4:85-87 — §2.2 row).
- No post-K edit contradicted the freeze: commit archaeology (§1.1) shows the G4
  blob unchanged across the K-closure commits (dd2f67a → e07ce57, blobs identical),
  the EBNF hash matches the G4 header hash and `ast_model_v2.json`'s `spec_sha256`,
  and `git status` on all grammar artefacts is clean. The identityField divergence
  predates the freeze (it is in the committed baseline), so it is a *ratification*
  item for M.1, not unauthorized drift.

### 6.3 Batch-L rulings & post-K drift

- **L-Q8**: CLI LSP snapshot ratified as carried baseline (Batch-L log:1419) —
  not grammar-touching.
- **L-Q9(c)**: ingestion golden regenerated and pinned under the **frozen** grammar
  — canonical hash `b2aec57a0b6ca6e3d40c136ca2cac6a6ec94ac1de0b7a78c3c6a71e9371f4b91`
  (L log:1211, carried at 1421); xm8 manifest entries updated under standing
  ratification protocol (L log:1213-1215).
- **Timeout collisions — test-side only**: `execution: { timeout 30 }` → `step_limit`
  (L log:1350; now tests/unit/test_ast.py:183, 214); `input.chord:16` fixture kept at
  `default_timeout: 30` because `timeout: 30` does not parse (L log:1181-1184).
  Root cause documented as grammar-side (mapKey exclusion) but *resolved test-side* —
  consistent with this analysis (§4.1).
- **x2021 fixture repair**: ratified "pure repair of impossible fixtures" (L
  log:1359-1376); pins `b58ea379…` / `f852eeb2…` (L log:1369-1370). Test-side only,
  no grammar artefact touched.
- **L closure**: 17,435 passed / 0 failed / 0 errors (L log:1396-1399); L explicitly
  recorded "grammar surfaces untouched per the Gap 4 boundary (L-R4)" and "all
  `timeout` keyword collisions resolved test-side" (L log:1423-1425).
- **M-R2 supersedes**: L's handoff note "ECOS-B owns cluster grammar unification"
  (L log:1425) and Batch-K Addendum 2 §7 are **overturned** by M-R2 — cluster grammar
  is now a Batch-M surface (Batch-M log:47). This draft's §2.2 cluster table reflects
  the M-R2 reality.
- **Post-K/L grammar drift found: none.** All L changes were test-side; the only
  grammar-adjacent residue is the pre-existing mapKey collision class that L
  resolved *around*, not through (§4.1).

---

## 7. Reconciliation plan for M.1 (diagnosis only — no mutations performed)

**Charter gates (binding):** M-R1 reopens the grammar gate only for the named surfaces
(Batch-M log:46); M-R2 absorbs cluster grammar into Batch M, superseding L-R4
(Batch-M log:47); M-R3 forbids duplicating IR/grammar entities — new entities only
where M.0 identifies a gap (Batch-M log:48).

**Canonical artefact recommendation:** **EBNF is the language spec (semantic source
of truth); the G4 is a generated artefact whose body-of-truth is the static
generator's inline `grammar_text`** (`scripts/generate_chord_g4_from_spec.py:30`),
kept hash-pinned to the EBNF (`Chord.g4:4` + `ast_model_v2.json` `spec_sha256`). The
tooling already supports this contract: `rebuild_chord_parser.sh` gates on
`reconcile_grammar.py --check` (62-63), regenerates G4 + AST model from EBNF-hash
emitters (71-72), and runs ANTLR + round-trip sanity (83-106). The dynamic generator
must **not** become the emitter (§1.3 divergence verdict). What the tooling cannot
yet do is *structural* verification — that is step 2 below. If true structural
generation (EBNF→G4 emitter) is wanted, it is an ECOS follow-up, not M.1.

**Ordered steps:**

| # | Step | Scripts/tests touched | Risk |
|---|---|---|---|
| 1 | Ratify the artefact contract above; re-verify byte-identity of shipped G4 vs static template at M.1 start | none (policy) | LOW — verified true today (§1.1) |
| 2 | Retire/guard dead emitters: `ebnf_to_g4.py`, `generate_chord_g4_from_spec_dynamic.py`, `generate_chord_g4_from_spec.py.backup` — deprecate banner + archive/ or explicit opt-in env | scripts only; verify zero imports first | Low; eliminates the clobber-the-frozen-G4 hazard |
| 3 | Extend `reconcile_grammar.py` with structural checks: rule-set diff EBNF↔G4, alternative count/order per rule, colon-policy lint (the §3 inversion), mapKey ⊇ ReferencePart set assertion, orphan-rule detector (937-951), heredoc-tag regex parity. Gate stays in `rebuild_chord_parser.sh:62-63` | `reconcile_grammar.py`, `rebuild_chord_parser.sh` | Low-medium: lint must be tuned to fire only on ratified drift, else the hard gate blocks unrelated work |
| 4 | **Ruling: key/keyword surface.** Recommend widening G4 `mapKey` with the 13 word tokens of Table B (timeout, with, parallel, wait, aggregate, continue, partial, freeze, inheritance, visibility, imports, capabilities, override) to meet EBNF `ReferencePart`; keep true/false/null non-key (lex as literals). Alternative: narrow EBNF ReferencePart (churns the spec text) | `Chord.g4` regen via rebuild; spec unchanged | Medium: ALL(*) ambiguity shifts in `graphBlock` (edge vs directive) and `mapEntry` alt-prefixes must be re-checked by an ANTLR run + `chord-sanity`; scena surface touched (M-R1 ✓); persona bodies unaffected (explicit tokens) |
| 5 | Colon policy: ratify optional-colon uniformly; relax G4 `COLON`→`(COLON)?` at 802-808, 886-896, 907; add `[":"]` to EBNF at 677-681, 725-728, 735 — or ratify G4-required and mutate EBNF. Fixtures (test_ast.py:320) currently pin the colon form either way | EBNF + G4 + regen | Medium: touches assembly + node surfaces (M-R1 ✓); no golden AST-shape change expected (colon optional) — verify via `generate_ast_model_from_spec.py` diff |
| 6 | Orphan interpolation rules (Chord.g4:937-951): delete, or implement `${…}/{{…}}` structurally per EBNF 90-95. Product ruling required; current behavior is lexical absorption + AST-builder post-parse (test_ast.py:289-296) | G4 + maybe lexer | Medium: fixture pins current post-parse behavior; changing the story changes AST nodes |
| 7 | Heredoc tag parity: G4 `[A-Z_][A-Z0-9_]+` → `[A-Z][A-Z0-9_]*` (EBNF-shape) or amend EBNF to the G4 shape; `tests/chord/syntax/test_parser_diagnostics_xm2.py:135-143` must keep failing on `<<bad` either way | EBNF or G4 | Low; check goldens for 1-char/`_`-leading tags first (**UNKNOWN** — not surveyed) |
| 8 | `identityField` Map↔value (frozen persona surface, M-R1 reopened): align. Survey fixtures/goldens for non-map `identity:` values first (**UNKNOWN**) | EBNF or G4 + regen; user sign-off per K Addendum | Medium: any persona edit needs explicit sign-off; goldens may shift |
| 9 | GraphEdge `nameWithVersion` alt (g4:830-832) + ScenaProviderEntry Map→value (g4:569-575) + graphDirective/GenericBlock widths: ratify G4-wider into EBNF or narrow G4. Fixture usage of `@`-edges: **UNKNOWN** — survey `tests/` + examples before ruling | EBNF and/or G4 | Low-medium; graphDirective change interacts with step-4 ambiguity re-check |
| 10 | Regenerate + full gates: `reconcile_grammar.py --check` (extended) → `rebuild_chord_parser.sh` (backup→gate→regen→ANTLR→sanity) → `generate_ast_model_from_spec.py` | generated artefacts | Medium: ast_model_v2.json regen can ripple to IR consumers |
| 11 | Update contract tests: `tests/unit/test_ast.py` (only if step 4/5 fixtures change), `tests/test_g5_timeout_semantics.py` (unaffected by widen), `tests/chord/syntax/test_parser_diagnostics_xm2.py` (negative cases must stay negative), `tests/test_golden_ingestion.py` + `tests/golden/invocations/*` — L-Q9(c) canonical hash `b2aec57a…` (L log:1211) | tests | Medium: xm8 standing action — any pinned-file change needs the ratification step (L log:1215) |
| 12 | Goldens/manifest: if any step changes AST shapes for `input.chord`, regenerate L-Q9(c) goldens + re-pin xm8 entries (L log:1213-1215 protocol); x2021 pins `b58ea379…`/`f852eeb2…` (L log:1369-1370) unaffected unless envelope-shaped ASTs change | goldens | Medium-high if triggered: requires user ratification round |

**Persona-surface guard:** steps 4-9 must no-op on the frozen persona rules
(spec/chord.ebnf:124-303 ≡ Chord.g4:33-286) except step 8's ratified identityField
alignment; the extended reconcile lint (step 3) should pin the 26+12+8 persona rule
shapes verbatim as a freeze tripwire.

---

## Top drift findings (severity-ordered, max 12)

1. **[breaking/exercised] Reserved-word map/kwargs keys** — EBNF `ReferencePart`/`Identifier`
   accepts `timeout` (and 15 more) as kwarg/map keys; G4 `mapKey` rejects them
   (spec/chord.ebnf:48-49, 100-104 vs Chord.g4:961-1042). Root cause of the L.6 and
   L-Q9(c) `timeout` failures (Batch-L log:1181-1184); golden `input.chord:16` is
   pinned to the narrowed reality. The formal root cause: EBNF never excludes
   reserved spellings from `Identifier` (ebnf:17 vs 25-46).
2. **[breaking/latent] 16-word mapKey exclusion set** (Table B, §4.2): every
   key-bearing rule (mapEntry, resources/ingress/registry/kwargs, graphDirective,
   GenericBlockField) silently diverges on the same class — one decision fixes
   ~9 rows.
3. **[breaking/latent] 41 G4-only reserved words** (Table C, §4.2) break every
   EBNF-legal identifier/alias position (assembly aliases, expansion aliases, node
   and stage names, invocation targets). No current fixture collides, but the spec
   and parser disagree about the identifier language itself.
4. **[breaking/exercised] OverrideEntry alt1 colon** — G4 requires `:`
   (Chord.g4:906-907), EBNF alt1 has none (ebnf:735); the shipped fixture
   (test_ast.py:320) uses the G4 form, so EBNF is out of sync with tested reality.
5. **[breaking/latent] Required-colon fields with no EBNF colon production** —
   assembly `inputs`/`output(s)` (ebnf:677-681 vs g4:802-808) and node
   `models`/`execution`/`memory` (ebnf:725-728 vs g4:886-896): each grammar rejects
   what the other accepts, in both directions.
6. **[breaking/latent, frozen surface] `identityField`** — EBNF `Map` (ebnf:167) vs
   G4 `value` (g4:85-87): the single intra-persona divergence inside the Batch-K
   frozen baseline; needs explicit M.1 ratification (gate reopened by M-R1).
7. **[structural/latent] Dead interpolation rules** — `interpolatedString`,
   `interpolationContent`, `interpolation`, `formatSpec` (Chord.g4:937-951) are
   unreachable and the wrong shape (`IDENTIFIER COLON IDENTIFIER`) vs EBNF's
   `${…}/{{…}}` (ebnf:90-95); StringValue lost its InterpolatedString alternative.
8. **[semantic/latent] Interpolation is lexical, not grammatical** — EBNF promises
   grammar-level interpolation; G4 absorbs it into STRING_LITERAL/HEREDOC and the
   AST builder post-parses (test_ast.py:289-296). Same tokens, different meaning.
9. **[breaking/latent] GraphEdge G4-wider** — `(mapKey \| nameWithVersion)`
   endpoints (Chord.g4:830-832) vs EBNF `ReferencePart` only (ebnf:694): G4 accepts
   `Main@1.0 -> Sub`, EBNF doesn't.
10. **[breaking/latent] ScenaProviderEntry Map→value** (ebnf:514-518 vs g4:569-575)
    and **GraphDirective/GenericBlock dual drift** (key subset + value widening,
    ebnf:695,718-719 vs g4:834-836,870-872).
11. **[breaking/latent] Heredoc tag shape** — G4 `[A-Z_][A-Z0-9_]+` (2+ chars,
    `_`-first allowed) vs EBNF `UpperLetter{UpperLetter\|Digit\|"_"}` (1+ chars,
    `A-Z` first) (Chord.g4:1208 vs ebnf:113); EBNF `RawPrefix` orphan (ebnf:111).
12. **[benign] Tooling drift** — `ebnf_to_g4.py` and
    `generate_chord_g4_from_spec_dynamic.py` are live clobber hazards (§1.3);
    `reconcile_grammar.py` is keyword-only and PASS is necessary-not-sufficient.

## Drift-count summary (Template C rows, §2.0-§2.7)

| Class | Rows | Notes |
|---|---|---|
| benign | 78 | incl. all-≡ confirmations for persona (except identityField), cluster, chorus, expansion, profile/posture, most scena |
| breaking | 19 rows (**4 exercised** / 15 latent) | exercised: ReferencePart (2.0), MapEntry (2.1), ScenaInvocationArg (2.4), OverrideEntry (2.6). Rows bundle constructs: the NodeModels/Execution/Memory row = 3 fields; the G4-only-reserved row = 41 words; Table-B class spans ~9 key-bearing rules |
| structural | 3 | StringValue interpolation alt, orphaned interpolation rules, RawPrefix/Tag EBNF-internal orphan |
| semantic | 1 | block-comment greediness (edge); interpolation lexical-vs-structural tracked as structural row 7 + semantic consequence |
| **Total** | **101** | non-benign = 23 rows (breaking 19 + structural 3 + semantic 1) |

**Headline counts for M.1 planning:** 4 exercised breaking rows (2 already worked
around test-side: `timeout` kwarg via `step_limit`/`default_timeout`; OverrideEntry
colon pinned by test_ast.py:320); 15 latent breaking rows; exactly **one** divergence
inside the frozen persona surface (identityField); **zero** post-K/L grammar drift
(§6); **zero** NATOS grammar surface (§5).

*— end of draft —*
