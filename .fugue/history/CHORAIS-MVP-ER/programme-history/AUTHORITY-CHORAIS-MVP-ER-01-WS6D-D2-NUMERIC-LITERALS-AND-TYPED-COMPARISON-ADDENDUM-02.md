# Programme History Record — Verbatim Authority Instrument Receipt

- **Programme:** CHORAIS-MVP-ER (Chorais MVP Execution Realisation)
- **Tranche:** CHORAIS-MVP-ER-01
- **Record class:** Authority instrument, recorded verbatim at receipt
- **Recorded by:** Zed (FM-M7 Fugue-Fast)
- **Date of receipt:** 2026-12-17
- **Status:** DRAFT FOR AUTHORITY ISSUE (recorded as received; no Executor modification)

---

# AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02
Chord Integer and Floating-Point Literals, Typed Numeric Evaluation and Comparison Semantics

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-D
Milestone: D2, Expanded Language Design
Classification: Binding design-scope amendment, evidence-only
Status: DRAFT FOR AUTHORITY ISSUE

Controlling instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-EXPANDED-LANGUAGE-SCOPE-AND-ARCHITECTURAL-DESIGN-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-ORDINAL-INDEX-PARSING-AND-EVALUATION-ADDENDUM-01

1. Authority Purpose

The Authority extends the D2 language-design assessment to establish native support for integer and floating-point numeric values.

The assessment SHALL determine whether Chord can correctly parse, preserve, validate, compare and evaluate numeric literals such as:

let temperature = 0.8
let count = 3

if ${temperature} >= 0.75 {
    // Conditional execution
}

The syntax is illustrative and remains subject to grammar verification.

No numeric-language implementation is authorised by this addendum.

2. Mandatory Numeric-Type Investigation

Zed SHALL inspect the existing Chord grammar, AST, IR, Effective IR and runtime contracts.

The investigation SHALL establish:

Whether integer literals are supported.
Whether decimal floating-point literals are supported.
Whether negative numeric literals are supported.
Whether numeric values retain their type through parsing and lowering.
Whether 0.8 is preserved as a number rather than a string.
Whether existing configuration fields accept floating-point values.
Whether comparison operators already exist.
Whether integer-to-float comparisons are supported.
Whether numeric values survive WS-3 binding.
Whether numeric values remain typed through journalling and replay.

Each finding SHALL distinguish implemented behaviour from proposed design.

3. Proposed Numeric Semantics

The Authority adopts the following preferred design principles.

Numeric types
integer: Whole-number values.
number: Finite numeric values, including decimals.

Comparison operators
==
!=
<
<=
>
>=

Intended behaviour
Expression	Expected result
0.8 > 0.7	true
0.8 >= 0.8	true
3 > 2	true
3 == 3.0	Subject to numeric-equivalence contract
0.8 < 1	true
"0.8" == 0.8	false or explicit type error, never implicit coercion
true == 1	false or explicit type error
0.8 > "0.7"	Explicit type error

The precise treatment of mixed integer/number equality SHALL be determined during D2 design.

No implicit string-to-number conversion is permitted.

4. Floating-Point Safety

Zed SHALL define how Chord handles:

Finite decimal values.
Negative values.
Zero and negative zero.
Numeric overflow.
Unsupported precision.
NaN.
Positive and negative infinity.
Floating-point equality.
Preferred policy

NaN and infinity SHALL NOT be accepted as ordinary authored numeric literals.

Comparisons SHALL remain deterministic and explicitly typed.

Zed SHALL assess whether exact decimal representation is necessary for particular configuration values, or whether existing runtime numeric semantics are sufficient.

No general arithmetic language is authorised by this assessment.

5. Configuration Compatibility

The investigation SHALL include existing numeric configuration values, particularly:

Model temperature.
Confidence thresholds.
Decision thresholds.
Ranking scores.
Voting weights.
Resource ceilings.

For example:

temperature: 0.8

Zed SHALL determine whether this is already valid Chord syntax and whether the value reaches its intended runtime consumer without stringification or precision loss.

A valid configuration literal does not automatically establish support for numeric expressions.

These are separate acceptance requirements.

6. Additional D2 Acceptance Gates
Gate	Requirement
LANG-AP33	Integer literal support verified
LANG-AP34	Floating-point literal support verified
LANG-AP35	Negative numeric literal support assessed
LANG-AP36	Numeric AST/IR type preservation specified
LANG-AP37	Typed numeric comparison contract specified
LANG-AP38	Mixed integer/number semantics specified
LANG-AP39	No implicit string/Boolean coercion
LANG-AP40	NaN/infinity and overflow handling specified
LANG-AP41	Numeric WS-3 binding compatibility assessed
LANG-AP42	Numeric EMR/replay preservation assessed
LANG-AP43	Existing numeric configuration compatibility verified
LANG-AP44	Parser-regeneration and certified-surface impact assessed

LANG-AP01..LANG-AP44 SHALL be individually evidenced.

7. Additional Deliverable

LANG-D19: Numeric Literals, Floating-Point Evaluation and Typed Comparison Assessment

The deliverable SHALL contain:

Existing grammar and lexer findings.
Integer and decimal literal examples.
AST/IR type-preservation analysis.
Numeric comparison rules.
Mixed-type compatibility.
Floating-point edge cases.
Configuration compatibility.
WS-3 and EMR implications.
Negative-path fixtures.
Required certified surfaces.
Recommended implementation scope.

8. Execution and Recording

Zed SHALL:

Record this addendum verbatim.
Inspect the existing numeric language contract.
Complete LANG-AP33..AP44.
Produce LANG-D19.
Reconcile the consolidated D2 grammar proposal.
Identify any frozen-contract implications.
Preserve the existing XM8 baseline.
Return the expanded D2 design package.
Await the separate implementation commission.

No grammar modification, parser regeneration, runtime implementation, Registry modification, XM8 re-freeze or remote push is authorised.

9. Final Authority Determination

D-1: Integer and floating-point support is ADDED TO D2 DESIGN SCOPE.
D-2: Native decimal literals and typed comparisons are PREFERRED MVP CAPABILITIES.
D-3: Numeric configuration and numeric expression support SHALL be assessed separately.
D-4: No implicit numeric coercion is authorised.
D-5: Deterministic numeric evaluation and replay are mandatory design requirements.
D-6: LANG-AP01..AP44 and LANG-D01..D19 are mandatory.
D-7: No behavioural implementation or parser regeneration is authorised.
D-8: XM8 and all standing-pause protections remain binding.
D-9: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: EXTEND WS6-D D2 DESIGN TO INCLUDE NATIVE NUMERIC LITERALS AND TYPED COMPARISON

Integers: Verify and preserve
Floating-point decimals: Verify and support where required
Numeric comparisons: Typed and deterministic
Configuration compatibility: Mandatory
Parser regeneration: Reserved for second commission
Remote push: Not authorised

End of Authority Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-NUMERIC-LITERALS-AND-TYPED-COMPARISON-ADDENDUM-02

---

*End of verbatim receipt record.*
