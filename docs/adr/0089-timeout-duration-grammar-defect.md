# ADR-0089: Timeout Duration Literal — Grammar/Raising Defect and Remediation

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
Date: 2026-09-22
References: [Grammar Reference](../chord/grammar_reference.md) | [tests/fixtures/concurrency](../../tests/fixtures/concurrency/)

## Context

The G.3/G.5 concurrency construct on scena stages accepts an optional timeout
clause:

```
stage Name > parallel timeout <duration> <mode> { ... }
```

Three authoritative sources currently disagree on the duration syntax:

| Source | Rule | Accepted surface form |
|---|---|---|
| `spec/chord.ebnf` (L410) | `TimeoutClause ::= "timeout" _ Integer "s" _ TimeoutMode` | `timeout 30s continue` |
| `chord/grammar/Chord.g4` (L430–434) | `timeoutClause : TIMEOUT NUMBER_LITERAL STRING_LITERAL timeoutMode` | `timeout 30 "s" continue` |
| `chord/ir/raising.py` (`_raise_stage_to_chord`, G.5 branch) | emits `f"timeout {seconds}s {mode}"` | `timeout 30s continue` |

Consequences observed today:

1. The parser (generated from `Chord.g4`) **rejects** `timeout 30s continue`
   with `mismatched input near 's' expected NUMBER_LITERAL, STRING_LITERAL`.
   The ANTLR grammar forces the unit to be a quoted string:
   `timeout 30 "s" continue`.
2. The raiser **emits** the unquoted form (`timeout 30s continue`), so every
   timeout-bearing chord fails round-trip: parse → IR → raise produces text
   the parser cannot re-parse. `chord-sanity` reports this as
   `RoundTripParseError` on timeout-bearing fixtures.
3. `tests/test_g5_timeout_semantics.py` parses `timeout 30s continue` source
   (contradicting the grammar) and asserts raised text contains
   `timeout 30s continue` (matching the raiser). Its round-trip re-parse
   assertions cannot pass under the current ANTLR grammar.
4. The AST visitor (`chord/parser/ast.py`, `visitScenaParallelQualifier`)
   reads only `NUMBER_LITERAL`, converts seconds → milliseconds, and **ignores
   the `STRING_LITERAL` entirely** — confirming the quoted unit is a grammar
   accident, not a design.

The seconds-only integer form is also unnecessarily narrow. Duration values
elsewhere in the runtime already recognize `ms|s|m|h`
(`_DURATION_RE` in `chord/ir/validator.py`), and callers reasonably want
`timeout 2m freeze`, not `timeout 120 "s" freeze`.

## Decision

Remediation has been implemented as a single coordinated change set; the
interim quoted-unit workaround was retired when the fixtures were migrated.

1. **Duration literal adopted across the stack.** The surface syntax is
   `timeout 30s continue`, `timeout 2m freeze`, `timeout 500ms partial`,
   `timeout 5h continue`. The legacy quoted-unit form (`timeout 30 "s"
   continue`) is no longer accepted by the parser.
2. **Fixtures migrated.** `tests/fixtures/concurrency/` uses duration
   literals (`30s`, `15s`, `10s`, `5s`, `2m`, `750ms`); `chord-sanity
   tests/fixtures/concurrency` passes 9/9 with full round-trip.

Implementation notes (what actually landed):

- **Lexer** (`scripts/generate_chord_g4_from_spec.py` G4 template, mirrored
  in `spec/chord.ebnf`): a single fused token
  `DURATION_LITERAL : INT ('ms' | 's' | 'm' | 'h') ;` (with `ms` listed first
  so it wins the lexer race against `m`+`s`). A separate unit token was
  rejected because single-letter units would hijack identifiers
  (`stage h`, `tool m`). Integer values only — no decimal durations
  (`1.5h` is expressed as `90m`).
- **Grammar**: `timeoutClause : TIMEOUT DURATION_LITERAL timeoutMode ;`
- **EBNF**: `TimeoutClause ::= "timeout" _ Duration _ TimeoutMode ;` with
  `Duration ::= Digit+ TimeUnit ;` and `TimeUnit ::= "ms" | "s" | "m" | "h" ;`
  (manually synced to the G4, which is generated from the embedded template
  in the generator script).
- **Parser visitor** (`chord/parser/ast.py`): `_duration_literal_to_ms`
  normalizes the fused token to `timeout_ms` with integer arithmetic
  (`ms`→×1, `s`→×1000, `m`→×60000, `h`→×3600000); zero and malformed
  durations raise `chord.parse_error`.
- **Raiser** (`chord/ir/raising.py`): `_format_duration_ms` emits the
  canonical form — the largest unit among `h/m/s/ms` that divides the value
  evenly (`120000`→`2m`, `90000`→`90s`, `1500`→`1500ms`) — so raised text is
  deterministic, lossless, and re-parses.
- **IR**: unchanged (`timeout_ms` + `timeout_mode`); milliseconds remain the
  single IR time unit, matching all runtime `timeout_ms` conventions.
- **Tests**: `tests/test_g5_timeout_semantics.py` uses duration literals
  throughout, and a `TestDurationUnits` class locks in `m`/`ms`/`h`
  normalization, canonical raising, round-trip, and zero-duration rejection.

## Consequences

Positive:

- single, human surface syntax (`30s`, `2m`) consistent with the EBNF and
  runtime duration conventions
- raiser output re-parses: round-trip holds for all concurrency fixtures
- G.5 tests become internally consistent again
- unblocks richer timeout expression (minutes/hours) for long-running stages

Negative:

- required a coordinated lexer/grammar/parser/raiser/spec change (done)
- legacy quoted-unit spellings (`30 "s"`) are rejected outright rather than
  deprecated with a transition window — no known producers emit them

Neutral:

- IR representation (`timeout_ms` + `timeout_mode`) is unchanged
- no runtime execution semantics change

## Rejected Alternatives

1. Keep the quoted-unit grammar (`30 "s"`) as the canonical form.
- Rejected: leaks a grammar artifact into surface syntax; contradicts EBNF,
  G.5 docs/tests, and the raiser.

2. Keep `30s` in the grammar but make the raiser emit `30 "s"`.
- Rejected: round-trip would hold only by canonicalizing to syntax the spec
  forbids; user-facing raised text would remain janky.

3. Seconds-only integer (`timeout 30s`, no other units).
- Rejected: needlessly narrow; runtime duration conventions already span
  `ms|s|m|h`.

## Compliance Notes

- Beta freeze compliance: fixtures-only today; remediation touches compiler
  internals under the documented pipeline ownership.
- Determinism: duration → `timeout_ms` normalization is total and stable;
  raiser canonical-unit choice is deterministic.
- Discovery: `tests/fixtures/concurrency/` added as the regression corpus for
  this construct (9 files: parallel actions, fan-out, timeout modes,
  strategy, wait join, aggregate, barrier, deterministic, full pipeline).