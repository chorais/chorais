# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L5-ORDINAL-INDEXING-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-01

WS6-D D2-L5: Literal Ordinal Indexing, Typed Reference Paths, Conditional Integration and Final D2 Acceptance

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D
Milestone: D2-L5
Execution model: FM-M7 Fugue-Fast
Classification: Binding implementation checklist and acceptance specification
Status: ISSUED (recorded verbatim by Executor)

Controlling authority

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02

Together with the D2-L4 Authority checkpoint disposition.

Starting preservation baseline

XM8 SHA-256:

88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922

Membership: 399
Status: X.M.8 LOCKED

Known interim drift: 13 attributed XM8 discrepancies.

The accepted L4 report confirms that conditional execution and its 32 mandatory fixtures passed, with no non-lockdown regression failures.

## 1. Purpose

The Authority directs Zed to complete the final D2 implementation milestone.

D2-L5 SHALL establish:

- Explicit literal ordinal-index parsing.
- Typed field/index path representation.
- Zero-based sequence evaluation.
- Nested indexed references.
- Compatibility with existing numeric-segment addressing.
- Immutable lexical-binding integration.
- Conditional-expression integration.
- WS-3 resolver compatibility.
- Deterministic replay.
- Final COMMISSION-02 acceptance evidence.

No new general-purpose indexing or expression subsystem is authorised.

## 2. Implementation Checklist L5-IMP01..L5-IMP20

A. Parsing and normalisation

- IMP01: Parse literal bracket references such as a.b[0].result.
- IMP02: Preserve typed field and index segments.
- IMP03: Support nested paths such as a.b[0].items[2].value.
- IMP04: Normalise bracket indexing to the accepted WS-3 traversal contract.
- IMP05: Preserve existing dotted numeric-segment references.
- IMP06: Reject negative, fractional, malformed and leading-zero bracket indices.

B. Runtime evaluation

- IMP07: Resolve sequence indices from zero.
- IMP08: Preserve the selected value's Chord type.
- IMP09: Reject out-of-range indices.
- IMP10: Reject indexing into unsupported containers.
- IMP11: Preserve mapping-key semantics.
- IMP12: Preserve explicit missing-field errors.

C. Language integration

- IMP13: Support indexed references in immutable let declarations.
- IMP14: Support indexed references in conditional expressions within the authorised grammar.
- IMP15: Preserve lexical-scope isolation.
- IMP16: Preserve WS6-C alias-indexed multiple-output addressing.

D. Architecture and evidence

- IMP17: Reuse the existing WS-3 resolver exclusively.
- IMP18: Preserve deterministic evaluation and journal-backed replay.
- IMP19: Reconcile all changed certified surfaces and XM8 drift.
- IMP20: Preserve legacy Chord execution compatibility.

L5-IMP01..IMP20 SHALL be individually evidenced.

## 3. Authoritative Reference Contract

### 3.1 Literal bracket indexing

The intended syntax is:

```
let first = stages.Deliberate.members.Rev.outputs[0]
let result = stages.Deliberate.members.Rev.outputs[0].statement
```

The bracket index SHALL denote sequence access.

### 3.2 Existing numeric-segment compatibility

The following references SHALL resolve equivalently when outputs is a sequence:

- stages.Deliberate.members.Rev.outputs.0.statement
- stages.Deliberate.members.Rev.outputs[0].statement

Important distinction: an index segment and a mapping field named "0" are not conceptually identical. The implementation SHALL preserve the existing WS-3 mapping behaviour and SHALL NOT reinterpret numeric mapping keys silently.

### 3.3 Nested indexing

```
stages.Deliberate.members.Rev.outputs[0].items[2].value
```

The implementation SHALL preserve segment order and typed traversal.

## 4. Mandatory Acceptance Fixtures

### 4.1 Basic ordinal indexing

| Fixture | Input | Expected result |
|---|---|---|
| F-L5-01 | items[0] | First element |
| F-L5-02 | items[1] | Second element |
| F-L5-03 | items[2] | Third element |
| F-L5-04 | items[0].value | Typed nested field |
| F-L5-05 | items[0].nested.result | Nested mapping traversal |
| F-L5-06 | items[0].children[1] | Nested sequence traversal |

Acceptance: correct zero-based ordering, correct typed values, no off-by-one errors, no stringification.

### 4.2 Bracket and dotted compatibility

| Fixture | Input | Expected result |
|---|---|---|
| F-L5-07 | items[0].value | Equivalent to items.0.value |
| F-L5-08 | items[1].value | Equivalent to items.1.value |
| F-L5-09 | Nested bracket and dotted paths | Equivalent values |
| F-L5-10 | Mapping containing key "0" | Existing mapping-key semantics preserved |

Acceptance: both accepted addressing forms use the same underlying WS-3 resolution machinery.

### 4.3 Negative indexing paths

| Fixture | Input | Expected result |
|---|---|---|
| F-L5-11 | items[-1] | Parse or validation failure |
| F-L5-12 | items[1.5] | Parse or validation failure |
| F-L5-13 | items[01] | Explicit invalid-index failure |
| F-L5-14 | items[] | Parse failure |
| F-L5-15 | items[abc] | Rejected computed index |
| F-L5-16 | items[999] | Out-of-range failure |
| F-L5-17 | scalar[0] | Unsupported-container failure |
| F-L5-18 | items[0].missing | Explicit unresolved-field failure |

Acceptance: every failure deterministic, machine-readable, fail-closed, free of silent fallback, attributable to the correct reference.

## 5. Immutable let Integration

| Fixture | Input | Expected result |
|---|---|---|
| F-L5-19 | let first = items[0] | Correct typed binding |
| F-L5-20 | let result = items[0].result | Correct nested binding |
| F-L5-21 | Two indexed bindings in one scope | Independent immutable values |
| F-L5-22 | Indexed binding in nested scope | Correct lexical visibility |

Required invariants: deterministic binding evaluation; indexed values immutable after binding; nested scopes do not mutate outer bindings; no second lexical-variable resolver; invalid indexed references prevent dependent execution.

## 6. Conditional Integration

The L4 evidence establishes that bare dotted references work in condition position, while ${...} interpolation and dotted numeric index segments have grammar limitations. L5 SHALL demonstrate the authorised bracket form.

| Fixture | Condition | Expected result |
|---|---|---|
| F-L5-23 | if items[0].reached where true | True branch |
| F-L5-24 | if items[0].reached where false | Else branch |
| F-L5-25 | if items[0].score >= 0.75 | Correct comparison branch |
| F-L5-26 | if items[0].value where value is numeric | Typed condition error |

Required invariants: Boolean-only conditional admissibility; no implicit truthiness; exactly one branch executes; unselected branches make zero provider calls; existing L3 Boolean evaluation semantics remain unchanged; governance admission remains effective.

${...} compatibility assessment: Zed SHALL separately report whether `${items[0].reached}` can be accepted in condition position without a broader grammar extension. This syntax is not automatically authorised for implementation.

## 7. WS6-C and Replay Integration

| Fixture | Scenario | Expected result |
|---|---|---|
| F-L5-27 | Alias-indexed multiple-output reference | Correct member/output identity |
| F-L5-28 | Repeated evaluation of indexed reference | Identical typed result |
| F-L5-29 | Journal-backed indexed replay | Same value, zero provider rediscovery |
| F-L5-30 | Missing indexed replay value | Explicit replay/reference failure |

The implementation SHALL preserve: authored alias identity, stable logical member identity, output index, accepted typed value, existing journal integrity, historical replay without Registry rediscovery.

## 8. End-to-End Integration

| Fixture | Scenario | Expected result |
|---|---|---|
| F-L5-31 | let binding → indexed reference → conditional branch | Correct execution and evidence |
| F-L5-32 | Legacy Chord execution without bracket references | Byte-compatible accepted behaviour |

F-L5-01..F-L5-32 SHALL be individually evidenced. A fixture SHALL NOT pass merely because its input parses.

## 9. Acceptance Gate Mapping

| Gate | Required fixtures |
|---|---|
| L5-AC01 | F-L5-01..03 |
| L5-AC02 | F-L5-04..06 |
| L5-AC03 | F-L5-07..09 |
| L5-AC04 | F-L5-10 |
| L5-AC05 | F-L5-11..15 |
| L5-AC06 | F-L5-16 |
| L5-AC07 | F-L5-17..18 |
| L5-AC08 | F-L5-19..26, F-L5-31 |
| L5-AC09 | F-L5-27..30 |
| L5-AC10 | F-L5-32 and targeted integration |

L5-AC01..L5-AC10: 10/10 PASS REQUIRED.

## 10. Mandatory Regression Plan

10.1 Targeted tests: D2-L1 grammar and parser tests; D2-L2 uses tests; D2-L3 expression and binding tests; D2-L4 conditional tests; D2-L5 ordinal-index tests; WS-3 binding and join tests; WS6-C multiple-output and alias tests; relevant EMR and replay tests; Chord sanity; relevant CLI and Scena integration tests. Mandatory result: zero new non-lockdown failures.

10.2 Final D2 full-unit regression at L5 completion against the final D2 behavioural baseline; preserve/attribute/remediate failures within authorised scope; the existing 13 attributed XM8 lockdown subfailures SHALL remain visible; no failing test may be reported as PASS.

10.3 Parser-regeneration exception: if L5 requires a grammar or parser change, the mandatory regeneration protocol applies.

## 11. XM8 Preservation

Zed SHALL: recompute affected protected-file digests; reconcile D1 and D2-L1..L5 drift; distinguish new, superseded and unchanged entries; verify zero unexplained drift; preserve the manifest unchanged; prepare the final D2 preservation inventory; carry that inventory into the WS6-D D7 re-freeze proposal.

New-file consideration: the final inventory SHALL identify whether these currently unpinned implementation surfaces should be proposed for future XM8 membership: chorais/runtime/expression_evaluator.py; chorais/runtime/uses_resolution.py. No new XM8 membership is authorised by this checklist.

## 12. Commission-Wide Acceptance

Zed SHALL reconcile COMM02-AC01..COMM02-AC24 across L1..L5, governance preservation, replay compatibility, legacy WS6-C compatibility, all required fixtures, full regression results, XM8 drift attribution, WS-LE scheduling preservation, and no unauthorised D3 progression. D2 completion is not automatic authority to commence D3.

## 13. Required L5 Deliverables

L5-D01: Implementation and changed-surface report.
L5-D02: F-L5-01..F-L5-32 fixture matrix.
L5-D03: L5-AC01..L5-AC10 acceptance matrix.
L5-D04: Typed reference-path and normalisation evidence.
L5-D05: Lexical-binding and conditional integration.
L5-D06: WS-3 and WS6-C compatibility.
L5-D07: Replay and provenance evidence.
L5-D08: Negative-path and error-classification evidence.
L5-D09: Targeted and full-regression report.
L5-D10: XM8 drift reconciliation and preservation inventory.
L5-D11: COMM02-AC01..AC24 final reconciliation.
L5-D12: Final D2 implementation recommendation.

## 14. Stop Conditions

Zed SHALL stop and return if: a second reference resolver becomes necessary; an unapproved grammar extension is required; a frozen public contract must change; existing WS-3 references change meaning; bracket indexing introduces implicit mapping-key conversion; computed indexing becomes executable; conditional evaluation admits non-Boolean truthiness; governance can be bypassed; replay requires provider or Registry rediscovery; an excluded certified surface requires modification; unexplained XM8 drift appears; a mandatory acceptance test fails without authorised remediation.

## 15. Recording and Authority Return

Zed SHALL: record this checklist verbatim; complete L5-IMP01..IMP20; implement and execute F-L5-01..F-L5-32; complete L5-AC01..AC10; run the required regression populations; reconcile COMM02-AC01..AC24; preserve the XM8 manifest; update the interim drift ledger additively; produce L5-D01..D12; append the milestone to the session log; update Working State additively; return one consolidated D2 completion package; STOP before D3.

No remote push, manifest re-freeze or historical rewriting is authorised.

## 16. Final Authority Determinations

- D-1: L5-IMP01..IMP20 are mandatory.
- D-2: F-L5-01..F-L5-32 are mandatory acceptance fixtures.
- D-3: L5-AC01..AC10 require 10/10 PASS.
- D-4: Literal zero-based bracket indexing is authorised.
- D-5: Existing WS-3 resolver semantics remain authoritative.
- D-6: Computed indexing remains deferred to WS-LE.
- D-7: ${...} condition-position support remains assessment-only unless separately authorised.
- D-8: Final targeted and full-unit regression are mandatory.
- D-9: XM8 preservation remains interim; re-freeze is separately authorised.
- D-10: COMM02-AC01..AC24 require final reconciliation.
- D-11: D3 progression remains Authority-reserved.
- D-12: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: DIRECT D2-L5 ORDINAL-INDEX IMPLEMENTATION AND FINAL COMMISSION-02 ACCEPTANCE

Implementation: Literal bracket indexing
Acceptance fixtures: 32 mandatory
Acceptance gates: 10 mandatory
Final regression: Complete unit suite
XM8: Locked, 399 members
D3: Not authorised
Remote push: Not authorised

End of Authority Checklist.

## Executor recording note (additive)

Recorded verbatim by Zed on 2026-12-18 against HEAD cecf2896, XM8 SHA-256 88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922 (399 members, LOCKED, untouched).

Authority override recorded: given the full unit suite was already executed for the first L5 pass, only targeted tests are required for any additional changes made to align to this checklist. This override stands for this commission ONLY; subsequent issues flagged through full-suite execution will be handled by the L6 milestone sweep.
