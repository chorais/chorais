# WS6-D D2-L3: Typed Expressions and Immutable Lexical Bindings
# Authority Acceptance Test Matrix 01

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L3-TYPED-EXPRESSIONS-AND-IMMUTABLE-BINDINGS-ACCEPTANCE-MATRIX-01

Authority: figurativelycthulhu
Executor: Zed
Controlling commission: COMMISSION-02, §8
Milestone: D2-L3
Classification: Binding acceptance specification
Status: DRAFT FOR AUTHORITY ISSUE

1. Acceptance Principles

Every fixture SHALL verify the relevant portions of:

Authored syntax and parsing.
AST type preservation.
IR and Effective IR carriage.
Static validation.
Runtime evaluation.
Expected result or explicit error.
Lexical-scope behaviour.
Determinism and replay, where applicable.

A fixture SHALL NOT pass solely because its input parses.

Expected failures SHALL be machine-readable and SHALL NOT be accepted as unclassified exceptions.

L3 implementation remains limited to immutable let, typed expressions and their supporting runtime contracts.

2. Scalar Type Recognition
L3-AC01: All five scalar types recognised
Fixture	Input	Expected result
F-L3-01	let x = 3	Integer value 3
F-L3-02	let x = 0.8	Number/float 0.8
F-L3-03	let x = "hello"	String "hello"
F-L3-04	let x = true	Boolean true
F-L3-05	let x = nil	Typed null/nil value
L3-AC02: Numeric type preservation
Fixture	Input	Expected result
F-L3-06	let x = -3	Signed integer -3
F-L3-07	let x = -0.8	Signed float -0.8
F-L3-08	let x = 5e3	Float 5000.0
F-L3-09	let x = 0.0	Float zero, not integer zero

All nine fixtures SHALL preserve type through AST, IR and runtime binding.

3. Typed Comparison Evaluation
L3-AC03: Comparison operators
Fixture	Expression	Expected result
F-L3-10	3 == 3	true
F-L3-11	3 != 4	true
F-L3-12	2 < 3	true
F-L3-13	2 <= 2	true
F-L3-14	4 > 3	true
F-L3-15	4 >= 4	true
L3-AC04: Mixed integer/float comparison
Fixture	Expression	Expected result
F-L3-16	3 == 3.0	true
F-L3-17	0.8 >= 0.75	true
F-L3-18	-0.0 == 0.0	true
F-L3-19	3 < 3.5	true

The evaluator SHALL use Chord's numeric type model rather than Python's general object equality.

4. Type Safety and Coercion
L3-AC05: Boolean/numeric separation
Fixture	Expression	Expected result
F-L3-20	true == 1	Not true; explicit typed policy
F-L3-21	false == 0	Not true; explicit typed policy
F-L3-22	true > 0	Typed comparison error

For F-L3-20 and F-L3-21, Zed SHALL apply the accepted equality policy consistently: either a typed error or false, but never numeric equivalence.

L3-AC06: String/numeric separation
Fixture	Expression	Expected result
F-L3-23	"0.8" == 0.8	Not true; explicit typed policy
F-L3-24	"3" < 4	Typed comparison error
F-L3-25	"true" == true	Not true; explicit typed policy

No implicit conversion is permitted.

5. Finite-Number Validation
L3-AC07: Non-finite numeric rejection
Fixture	Input	Expected result
F-L3-26	let x = 1e400	expression.literal_not_finite
F-L3-27	let x = -1e400	expression.literal_not_finite
F-L3-28	Non-finite bound numeric value	Explicit finite-number error

The implementation SHALL reject NaN and infinity as ordinary Chord numeric values.

No silent stringification, saturation or fallback to zero is permitted.

6. Immutable Lexical Bindings
L3-AC08: Immutability
Fixture	Input	Expected result
F-L3-29	let x = 3; x = 4	Assignment rejected
F-L3-30	let x = 3; let x = 4	Duplicate binding rejected
F-L3-31	let x = 3; let y = x	y == 3; x unchanged

The exact reference syntax in fixture source SHALL follow the accepted D2 grammar.

L3-AC09: Scope and shadowing
Fixture	Scenario	Expected result
F-L3-32	Inner scope reads outer x	Outer value visible
F-L3-33	Inner scope declares another x	Inner value shadows outer
F-L3-34	Inner scope exits	Outer x unchanged
F-L3-35	Sibling scope references private binding	Explicit scope error

These tests SHALL exercise the implemented lexical-scope machinery. They SHALL NOT require premature D2-L4 conditional execution.

L3-AC10: Invalid references
Fixture	Scenario	Expected result
F-L3-36	let y = x before x exists	Forward-reference error
F-L3-37	Reference to undeclared binding	Missing-binding error
F-L3-38	Cyclic lexical dependency	Explicit cycle/forward-reference rejection
F-L3-39	Lexical name conflicts with Registry alias	Namespaces remain separate
7. Boolean Expression Evaluation

The following fixtures support L3-AC03 and the future L4 conditional contract.

Fixture	Expression	Expected result
F-L3-40	true and false	false
F-L3-41	true or false	true
F-L3-42	not false	true
F-L3-43	(3 > 2) and (0.8 >= 0.75)	true
F-L3-44	1 and true	Typed Boolean-operand error

Boolean operators SHALL NOT use implicit truthiness.

8. Provenance, Replay and Regression
L3-AC11: Binding evidence and replay
Fixture	Scenario	Expected result
F-L3-45	Binding from accepted WS-3 output	Correct value and provenance
F-L3-46	Replay accepted binding	Same type and value; zero provider rediscovery
F-L3-47	Repeated deterministic evaluation	Identical typed result and ordering
L3-AC12: Integration and regression
Fixture	Scenario	Expected result
F-L3-48	Existing Chord fixtures and targeted WS5/WS6 regression	No new functional regression

The regression SHALL include relevant L1 and L2 compatibility suites.

9. Acceptance Gate Mapping
Gate	Required fixtures
L3-AC01	F-L3-01..05
L3-AC02	F-L3-06..09
L3-AC03	F-L3-10..15, 40..44
L3-AC04	F-L3-16..19
L3-AC05	F-L3-20..22
L3-AC06	F-L3-23..25
L3-AC07	F-L3-26..28
L3-AC08	F-L3-29..31
L3-AC09	F-L3-32..35
L3-AC10	F-L3-36..39
L3-AC11	F-L3-45..47
L3-AC12	F-L3-48 and targeted regression

All 48 fixtures SHALL be individually evidenced.

10. Mandatory Evidence Format

For each fixture, Zed SHALL record:

Fixture ID.
Acceptance gate.
Authored Chord input or constructed runtime scenario.
Expected typed result or failure.
Actual result.
AST/IR assertions where applicable.
Error classification.
Relevant journal/provenance assertions.
PASS/FAIL.
Test file and test function.

No fixture SHALL be marked PASS without an executable assertion.

Tests that intentionally exercise a future L4 capability SHALL instead test the existing L3 evaluator directly.

11. Regression and XM8 Preservation

The Executor SHALL:

Run all 48 L3 fixtures.
Run targeted L1/L2 regression.
Run affected WS5/WS6 suites.
Run relevant binding and replay tests.
Reconcile protected-surface digests.
Verify XM8 manifest preservation.
Attribute every residual lockdown subfailure.
Report any new non-lockdown failure as a blocking regression.

The nine previously attributed XM8 digest subfailures remain known exceptions, not passing tests.

No XM8 re-freeze is authorised.

12. L3 Completion Criteria

D2-L3 may be submitted for Authority acceptance only when:

F-L3-01..F-L3-48: 48/48 PASS.
L3-AC01..L3-AC12: 12/12 PASS.
No implicit coercion.
No mutable bindings.
No lexical-scope leakage.
No second resolver.
No unexplained regression.
All protected-surface drift attributed.
XM8 unchanged.
Replay evidence complete.
No D2-L4 implementation undertaken.

Any test requiring an unimplemented language construct SHALL be executed against the appropriate L3 evaluator or scope abstraction, not falsely reported as a completed runtime capability.

13. Authority Direction

Zed SHALL:

Record this matrix additively.
Implement the 48 fixtures.
Execute the L3 test suite.
Remediate failures within authorised L3 scope.
Produce the L3-AC01..AC12 evidence matrix.
Preserve the XM8 and interim drift-ledger controls.
Return the completed L3 checkpoint.
STOP at the L3/L4 boundary.

No D2-L4 commencement, XM8 re-freeze, remote push or publication is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ADOPT D2-L3 TYPED-EXPRESSION AND IMMUTABLE-BINDING ACCEPTANCE MATRIX

Fixtures: F-L3-01..F-L3-48
Acceptance gates: L3-AC01..L3-AC12
Language scope: Immutable let, typed expressions
Numeric semantics: Finite, typed, no implicit coercion
Replay: Deterministic, provenance-preserving
XM8: Locked, unchanged
Next checkpoint: D2-L3/L4 boundary
Remote push: Not authorised

End of Authority Acceptance Matrix.
