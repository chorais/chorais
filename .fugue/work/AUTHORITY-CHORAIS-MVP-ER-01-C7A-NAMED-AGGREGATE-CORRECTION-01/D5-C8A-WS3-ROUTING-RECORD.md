# D5: C-8a WS-3 Routing Record — Unresolved Invocation References

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Concern identifier

**C-8a — Unresolved invocation references carried literally without diagnostic.**

Destination (§8 binding table): **CHORAIS-MVP-ER-01 / WS-3 (Data Flow,
Interpolation and Memory)** — design and acceptance obligation, not optional
enhancement. WS-3 remains unopened; this record grants no implementation
authority. FCQR Stream G row added by addendum (INDEX.md), pointing here.

## 2. Accepted finding

An authored reference in a tool invocation argument can resolve against
nothing and still be carried into the runtime as literal text with **no
diagnostic**:

- `tool Hello_you(value: "{{name}}")` serialises to the authored `${name}`
  form and travels verbatim into the invocation arguments (WS-1 finding 2a,
  inherited; pinned by
  `tests/unit/test_aggregate_strategy.py::TestAggregateBindingPins::test_ab09_unresolved_reference_carried_literally`,
  asserting `invocations[0]["arguments"]["value"] == "${name}"`).
- The same limitation applies to declared input references such as
  `{{inputs.greeting}}` (commission §6.1).
- Observed originally at the aggregate locus (RC-FCP-1A AB-09, D8/D10 of
  AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01),
  but the serialisation pathway is the general invocation-argument carriage,
  not aggregate-specific.

## 3. Why this is a semantic-integrity concern

A reference requiring resolution is indistinguishable at runtime from an
author who intentionally wrote the literal string `${name}`. Silent literal
carriage violates the principle (§6.1): *a reference requiring resolution
SHALL NOT silently become a literal argument merely because no binding was
found* — while intentional literal behaviour must remain available. The two
cannot be distinguished today because no resolution contract exists.

## 4. WS-3 responsibilities (§6.1, binding)

WS-3 SHALL establish, by design and acceptance:

1. The distinction between literal strings and references requiring resolution.
2. The authoritative invocation-binding environment.
3. Resolution precedence.
4. Missing-reference behaviour (explicit failure, not silent carriage).
5. Type preservation through resolution.
6. Error attribution.
7. Provenance.
8. Replay semantics.

No interpolation syntax or binding precedence is selected by this record;
all of §6.1's design decisions belong to WS-3.

## 5. Future acceptance requirements (WS3-C8A-01..06, §7 binding)

| ID | Concern | Required behaviour |
|---|---|---|
| WS3-C8A-01 | Valid declared input | Resolves to the intended value |
| WS3-C8A-02 | Unknown reference | Explicit failure |
| WS3-C8A-03 | Intentional literal | Preserved without unintended interpolation |
| WS3-C8A-04 | Conflicting binding sources | Documented precedence or explicit ambiguity |
| WS3-C8A-05 | Typed argument | Type preserved |
| WS3-C8A-06 | Replay | Binding source attributable |

These are future acceptance requirements — **not** tests authorised for
implementation under C-7a. The AB-09 pin remains in force until WS-3 changes
the contract; any change will be loud (the pin asserts literal carriage).

## 6. Preservation notes

- Original originating evidence (WS-1 finding 2a; RC-FCP-1A D8/D10/AB-09)
  preserved unchanged; this record routes, it does not rewrite.
- No duplicate FCQR concern created; Stream G rows reference this record.
- Reconsideration trigger: WS-3 commissioning (Authority decision), or any
  proposal touching interpolation, binding precedence or invocation
  serialisation.
