AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-FINAL-ACCEPTANCE-AND-M2-PROGRESSION-DISPOSITION-01
LE-M1 Computed Indexing Acceptance, Parser Regeneration, Regression Reconciliation and Successor Boundary

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M1
Disposition: GREEN / ACCEPT
Status: DRAFT FOR AUTHORITY ISSUE

1. Authority Decision

The Authority ACCEPTS LE-M1 AS GREEN, subject to the explicit preservation qualifications recorded below.

The completed WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-REPORT-01.md establishes that computed indexing has been implemented through the existing expression-evaluation and WS-3 resolution architecture, with strict parser regeneration and production CLI acceptance evidence.

LE-M1 is accepted as implementation-complete.

This acceptance does not automatically release LE-M2.

2. Acceptance Evidence
Population	Accepted result
LE-M1-IDX01..IDX12	12/12 PASS
LE-M1-GEN01..GEN12	12/12 PASS
LE-M1-GOLD01..GOLD12	12/12 PASS
LE-M1-DARK01..DARK16	16/16 PASS
LE-M1-INT01..INT14	14/14 PASS
LE-M1-AC01..AC24	24/24 PASS
New fixture population	56 passed, 14 subtests
Full-unit regression	11,629 passed / 6 attributed failures / 12 skipped
Unexplained XM8 drift	Zero

The Authority accepts the single post-regeneration full-unit sweep as satisfying the commissioned execution policy.

The three additional corpus failures were attributed to parser-digest assertions and subsequently graduated without further product-source changes.

3. Accepted Language Contract

The Authority accepts computed indexing with the following semantics:

Evaluated indices must be non-negative integers.
Boolean indices are rejected independently of Python's integer subtype behaviour.
Float, string, nil and negative indices fail explicitly.
Index expressions evaluate deterministically.
Canonical ordinal segments use the existing WS-3 resolver.
Existing literal ordinal indexing remains unchanged.
Immutable lexical binding remains binding.
Unsupported arithmetic remains fail-closed.
Existing governance and replay contracts remain preserved.
Accepted implementation boundary

Computed indexing is accepted in the authorised evaluated operand positions:

Binding values.
Conditional expressions.
where predicates.
Supported runtime marker resolution.

Lexical computed indexing remains outside the accepted scope.

No general lexical-indexing expansion is authorised by this acceptance.

4. Parser Regeneration Acceptance

The Authority accepts the reported strict regeneration process:

Canonical EBNF reconciled.
Generator grammar text reconciled.
Chord.g4 regenerated.
ANTLR 4.13.2 verified.
Generated parser artifacts regenerated through the accepted script.
Grammar reconciliation checks passed.
No manual generated-file edits.
Mandatory full-unit regression executed.

The generated parser digest is recorded as:

fc2221cf…

Parser-pin graduations

The Authority accepts the FA/FB/FC/FD corpus parser-pin graduations as test-assertion reconciliation against the newly regenerated parser.

These are not treated as behavioural golden rewrites.

The accepted historical parser evidence SHALL remain preserved in the LE-M1 report.

5. Certified-Surface Addendum

The Authority acknowledges the additional modification to:

chord/emitter/common.py

The reported change is a five-line computed-index round-trip correction for where predicates.

Determination

ACCEPT AS A NARROW CERTIFIED-SURFACE ADDENDUM.

The acceptance is limited to the exact recorded change and digest.

It does not establish general authority to modify surfaces outside future commissions.

Minimum-change confirmation

The Authority accepts that:

chord/ir/types.py remained unchanged.
chord/ir/effective_builder.py remained unchanged.
No second expression evaluator was introduced.
No second WS-3 resolver was introduced.
6. Regex Defect Disposition

The implementation identified a capturing-group truncation defect in the computed-marker bracket scanner.

The defect could have incorrectly transformed a negative index into a positive ordinal.

The corrected non-capturing expression was applied before fixture acceptance.

Determination

ACCEPT FOUND-AND-FIXED DEFECT WITH REGRESSION COVERAGE.

The Authority accepts DARK05 and DARK11 as evidence that negative and malformed bracket operands now fail explicitly rather than being silently transformed.

No further correction is required solely for this finding.

7. FM-M9 Production Conformance

The Authority accepts the reported production CLI evidence.

INT14 exercised authored computed-index Chord through the ordinary production bootstrap pathway using the real SP-A wheel in an isolated child process.

The evidence includes:

Actual production CLI invocation.
Computed-index resolution.
Typed argument materialisation.
Existing governance admission.
Existing execution pathway.
No second resolver.

LE-M1 computed indexing is accepted as production-conformant within its commissioned scope.

This does not imply that all future lexical indexing or collection iteration forms are supported.

8. Regression and Preservation
XM8

Manifest SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

The accepted drift ledger now contains:

19 previously attributed members.
6 newly attributed LE-M1 members.

Total: 25 attributed members, zero unexplained.

Existing preservation qualifications

The three accepted failures remain:

M7 exempt-surface digest.
Persona M7 pin.
DS18 stale-manifest assertion.

No XM8 re-freeze, M7 re-pin or historical golden rewrite is authorised.

Standing governance

All thirteen standing pauses remain binding.

FCQR remains:

Concern	Status
R-17	OPEN
R-27	OPEN
R-28	CLOSED
R-29	OPEN
R-30	OPEN

No FCQR mutation is authorised.

9. LE-M2 Progression

The Authority confirms that the next scheduled milestone is:

LE-M2: Immutable define Publication.

Its implementation commission should establish:

Wider-scope immutable publication.
Single-assignment semantics.
Typed duplicate-publication rejection.
Publication scope and lifetime.
Compatibility with existing lexical let.
Publication provenance.
Journal and replay carriage.
Parallel-publication conflict handling.
Future LE-M3 loop-publication compatibility.
Production CLI conformance.
Important restriction

LE-M2 remains NOT RELEASED.

A separate implementation commission must establish the exact certified surfaces, grammar-regeneration requirements, fixtures and acceptance gates.

10. Mandatory Final Preservation

The pre-WS-LE-closure preservation requirement remains binding.

The reserved future instrument is:

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01

It SHALL be issued before WS-LE closure.

The final preservation assessment SHALL compare the pre-M1 rollback anchor against the completed WS-LE implementation state.

No premature re-freeze is authorised.

11. Recording Direction

Zed SHALL:

Record this acceptance instrument verbatim.
Mark LE-M1 ACCEPTED GREEN.
Preserve the LE-M1 evidence package.
Record the certified-surface addendum.
Record the parser-pin graduations.
Record the regex defect disposition.
Update the XM8 drift ledger additively.
Append the session log.
Update the active tranche.
Return acceptance-recording evidence.
STOP before LE-M2 implementation.

No remote push is authorised.

12. Final Authority Determinations

D-1: LE-M1 is ACCEPTED GREEN.

D-2: All commissioned acceptance populations are accepted.

D-3: Strict parser regeneration is accepted.

D-4: The single full-unit regression sweep is accepted with six attributed failures.

D-5: The parser-pin graduations are accepted.

D-6: The chord/emitter/common.py certified-surface addendum is accepted.

D-7: The found-and-fixed bracket-scanner defect is accepted.

D-8: Computed indexing is accepted as production-conformant within the authorised scope.

D-9: Lexical computed indexing remains outside the accepted scope.

D-10: LE-M2 remains subject to a separate commission.

D-11: The LE-M3 for each and with scope amendment remains binding.

D-12: LE-M4 Model A′ remains the preferred initial handler scope.

D-13: The final WS-LE preservation checkpoint remains mandatory.

D-14: XM8, M7, FCQR and all thirteen standing pauses remain unchanged.

D-15: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT LE-M1 COMPUTED INDEXING, STRICT PARSER REGENERATION AND PRODUCTION CONFORMANCE

LE-M1: GREEN / ACCEPTED
Computed indexing: IMPLEMENTED
Parser regeneration: ACCEPTED
Golden/dark/integration: ACCEPTED
XM8: 405 MEMBERS, LOCKED
LE-M2: NOT RELEASED
LE-M3: for each + with RESERVED
LE-M4: MODEL A′ RESERVED
Final preservation: MANDATORY
Remote push: NOT AUTHORISED

End of Authority Instrument.
