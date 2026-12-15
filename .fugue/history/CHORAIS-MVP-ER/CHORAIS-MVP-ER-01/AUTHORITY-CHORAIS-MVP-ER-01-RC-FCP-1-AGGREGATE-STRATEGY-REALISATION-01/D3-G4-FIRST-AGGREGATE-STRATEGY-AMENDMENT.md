# D3: G4-First Aggregate Strategy Amendment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed · Date: 2026-12-14

## §5.1 G4-first sequence

Chord.g4 is generated from the inline `grammar_text` in
`scripts/generate_chord_g4_from_spec.py` (which is itself generated-checked
against `spec/chord.ebnf`). The RC-WS4-6 accepted interpretation of the
G4-first requirement applies: the generator's grammar source is the first
change point.

Recorded amendment sequence:

1. Baselines preserved (D1 pre-change digests).
2. `scripts/generate_chord_g4_from_spec.py` inline `grammar_text` amended:
   `scenaAggregateQualifier` extended from
   `GT AGGREGATE (timeoutClause)?` to
   `GT AGGREGATE (timeoutClause)? (scenaStrategyQualifier)?`.
   No new tokens introduced; no other production touched.
3. `spec/chord.ebnf` aligned with the identical aggregate-qualifier change.
4. `scripts/reconcile_grammar.py --check` hard gate passed (D4).
5. `scripts/rebuild_chord_parser.sh` executed (canonical rebuild, §5.2) —
   single invocation, exit 0, backup `.generated-backup/2026-12-14/120542/`.
6. AST reconciliation (D5), IR carriage (D6), runtime validation (D9/D11).

## §5.3 Permitted grammar change — verbatim

The complete amendment to the generator's `grammar_text` (with its comment
block, inserted immediately after `scenaWaitQualifier`):

```
// RC-FCP-1: Level-S aggregate strategy authoring — the existing
// scenaStrategyQualifier is optional on the aggregate qualifier, exposing the
// already-realised coordinator strategy vocabulary (all/first/any/quorum_<n>)
// through Chord. No new tokens. > wait retains its NAMED semantics (D3 §4).
scenaAggregateQualifier
    : GT AGGREGATE (timeoutClause)? (scenaStrategyQualifier)?
    ;
```

The matching `spec/chord.ebnf` alignment is the same production.

`scenaWaitQualifier` is UNCHANGED (`GT WAIT IDENTIFIER (COMMA IDENTIFIER)*
(timeoutClause)?` — no strategy clause; D3 §4 of the WS-4 D3 record and
Commission §2.3 preserved). `scenaStrategyQualifier` itself is UNCHANGED and
is reused as-is.

## Change-surface accounting (§5.3 boundary)

| Surface | Change | Authorisation |
|---|---|---|
| `scripts/generate_chord_g4_from_spec.py` | aggregate-qualifier production only | §5.1/§5.3 |
| `spec/chord.ebnf` | aggregate-qualifier production only | §5.1/§5.3 |
| `chord/grammar/Chord.g4` | regenerated from amended source | §5.2 |
| `chord/parser/generated/*` | regenerated (canonical script) | §5.2 |
| `chord/parser/ast.py` | aggregate-visitor strategy carriage (D5) | §6 |
| `chord/ir/builder.py` | `_extract_level_s_strategy` (D6) | §6 |
| `chorais/runtime/runtime_loop.py` | empty-scope refusal + strategy consumption wiring (D6/D7) | §7 |
| `chorais/runtime/parallel_coordinator.py` | **UNCHANGED** — digest `59cb23b7…` equals D1 pre-digest | ST-05/§14 respected |
| `chord/parser/generated/ChordLexer.py` | **UNCHANGED** — digest `cfc9c0c6…` equals D1 pre-digest | no new tokens (§5.3) |
| `tests/fixtures/mvp/lockdown_manifest.json` | **UNCHANGED** — digest `c29c6aeb…` equals D1 pre-digest | §13 respected |

## §15 Stop-condition status

ST-01 (grammar change exceeds `scenaAggregateQualifier`): NOT TRIGGERED — the
entire grammar amendment is one optional clause on one production.
