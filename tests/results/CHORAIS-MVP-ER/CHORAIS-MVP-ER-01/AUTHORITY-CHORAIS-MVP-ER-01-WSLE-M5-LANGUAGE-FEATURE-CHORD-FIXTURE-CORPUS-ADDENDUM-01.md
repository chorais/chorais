# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 6ca145a5, 2026-12-21. Drafted-for-authority text below transcribed without amendment.

---

INSTRUMENT
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01
Canonical Chord Language Demonstrations, Executable Golden/Dark Fixtures and Documentation-Ready Evidence

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Milestone: LE-M5
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01
Classification: Additive fixture and conformance-evidence authority
Methodology: FM-M7 and FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority extends LE-M5 to require a representative corpus of authored .chord files demonstrating the language features implemented through WS6-D and WS-LE.

The corpus SHALL:

Use actual accepted Chord syntax.
Execute through the canonical production bootstrap.
Demonstrate individual language features.
Demonstrate representative combined features.
Include typed negative-path examples.
Preserve governance and security.
Preserve deterministic evidence.
Support future documentation generation.
Avoid introducing unsupported syntax.
Remain regression-tested.

The corpus SHALL consist of real Chord files, not merely Python-constructed AST or IR fixtures.

2. Corpus Location and Structure

Zed SHALL identify the existing canonical fixture conventions.

The preferred location is:

tests/fixtures/wsle/language_features/

The exact destination SHALL follow the repository's established fixture structure.

Required organisation
golden/: Successful language demonstrations.
dark/: Expected typed failures.
integration/: Multi-feature execution journeys.
README.md: Fixture index and execution instructions.
manifest.json: Fixture identities, capabilities, expected outcomes and test references.

These are proposed organisational conventions, not mandatory new runtime structures.

3. Mandatory Golden Chord Fixtures
LE-M5-CF-G01..G18
Fixture	Required demonstration
G01	Basic authored Chord execution
G02	Typed scalar expressions
G03	Immutable lexical let
G04	Boolean condition evaluation
G05	if / else branching
G06	Numeric and Boolean comparisons
G07	Literal ordinal indexing
G08	Computed indexing
G09	Nested reference indexing
G10	Immutable define publication
G11	Downstream ${definitions.name} consumption
G12	Bounded for each
G13	Immutable current-item references
G14	Nested bounded iteration
G15	Persona-scoped with
G16	with all fan-out
G17	Authored stage ...: error
G18	Existing on_error transition

18/18 PASS required.

4. Mandatory Dark Chord Fixtures
LE-M5-CF-D01..D16
Fixture	Required failure
D01	Mutable assignment rejected
D02	Non-Boolean condition rejected
D03	Invalid numeric comparison
D04	Negative computed index
D05	Non-integer computed index
D06	Out-of-range index
D07	Duplicate define publication
D08	Forward publication reference
D09	Non-iterable for each
D10	Iteration ceiling exceeded
D11	Unknown with persona
D12	Unsupported with stage kind
D13	Unsupported ERROR-stage body
D14	Unsupported recovery strategy
D15	Governance refusal
D16	Unsupported try/catch/finally
Dark fixture contract

Each fixture SHALL specify:

Expected parse/runtime phase.
Canonical error code.
Expected exit status.
Expected governance disposition.
Expected provider/tool call count.
Whether journal evidence is expected.

16/16 PASS required.

5. Integration Chord Fixtures
LE-M5-CF-I01..I10
Fixture	Required journey
I01	Stage output → WS-3 reference → typed result
I02	Typed expression → conditional → tool invocation
I03	Computed index → define → downstream binding
I04	Returned collection → for each → typed results
I05	Nested iteration → current-item references
I06	Persona roster → with → deterministic outputs
I07	Tool failure → on_error → authored ERROR stage
I08	Failed-but-complete execution
I09	Journalled execution → recorded replay
I10	Multi-feature Chord combining let, if/else, computed indexing, define and bounded iteration

10/10 PASS required.

6. Fixture Execution Requirements

Every positive fixture SHALL:

Parse through the production Chord parser.
Lower through FileIR and EffectiveIR.
Materialise canonical Scena.
Execute through the accepted bootstrap/runtime pathway.
Assert typed results.
Assert deterministic execution.
Assert governance admission.
Assert relevant provenance.
Assert journal evidence where applicable.
Record PASS/FAIL.
Provider/tool policy

Use:

Deterministic built-in tools.
The accepted SP-A wheel.
Existing authorised simulated providers where appropriate.

No external network, destructive tool or unapproved provider invocation is required.

Replay

Recorded replay fixtures SHALL assert zero provider/tool reinvocation and zero Registry/CSP rediscovery.

7. Golden/Dark Fidelity

The corpus SHALL preserve the distinction between:

Golden: Accepted behaviour demonstrated successfully.

Dark: Unsupported or prohibited behaviour rejected with the expected typed error.

Mandatory rule

A dark fixture SHALL NOT be made to pass by weakening a rejection guard.

A golden fixture SHALL NOT pass merely because the parser accepts the source.

Every fixture must establish its intended behavioural contract.

8. Documentation Readiness

Each fixture SHALL include metadata sufficient for future documentation use:

Fixture ID.
Feature name.
Originating milestone.
Intended learning objective.
Source file.
Expected result.
Required configuration.
Production interface.
Test reference.
FM-M9 classification.
Documentation-matrix mapping.
Documentation-matrix linkage

Where relevant, Zed SHALL associate fixtures with:

DOC-EX-063..070
DOC-WT-014..019
DOC-TUT-013/014
Important restriction

The fixtures SHALL NOT automatically change these matrix entries from EVIDENCE-PENDING to COMPLETE.

Documentation implementation and acceptance remain separately governed.

9. Acceptance Gates
LE-M5-CF-AC01..AC16
Gate	Required result
AC01	Canonical fixture location verified
AC02	Fixture manifest complete
AC03	All fixtures are actual .chord sources
AC04	Accepted syntax used
AC05	GOLD G01..G18 PASS
AC06	DARK D01..D16 PASS
AC07	Integration I01..I10 PASS
AC08	Production bootstrap execution demonstrated
AC09	Typed results verified
AC10	Governance/refusal preserved
AC11	Journal/replay evidence preserved
AC12	Deterministic double-run evidence
AC13	Documentation-matrix mappings complete
AC14	FM-M9 classifications correct
AC15	No product-source or grammar change
AC16	Corpus acceptance report complete

16/16 PASS required.

10. Required Deliverables

CF-D01: Fixture Location and Manifest.

CF-D02: Golden Chord Corpus.

CF-D03: Dark Chord Corpus.

CF-D04: Integration Chord Corpus.

CF-D05: Executable Fixture Runner.

CF-D06: Typed Error and Result Evidence.

CF-D07: Governance and Replay Evidence.

CF-D08: Documentation-Matrix Mapping.

CF-D09: FM-M9 Classification Register.

CF-D10: CF-AC01..AC16 Acceptance Matrix.

CF-D11: Corpus Regression Artifact.

CF-D12: Final Fixture-Corpus Recommendation.

11. Regression and Preservation

The fixture corpus SHALL be included in LE-M5's targeted regression and final full-unit assessment.

Suite-once discipline

The corpus should be completed and validated before the mandatory LE-M5 full-unit sweep.

If the fixture runner is included in tests/unit, its tests SHALL contribute to the full-unit population.

If the corpus uses a separate runner, its evidence SHALL be reconciled alongside the full-unit suite.

No second full sweep is required solely to duplicate fixture evidence.

Preservation
XM8 remains locked.
M7 pins remain unchanged.
Existing golden files remain unchanged.
Historical dark fixtures remain unchanged.
FCQR statuses remain unchanged.
All thirteen standing pauses remain binding.
No remote push is authorised.
12. Stop Conditions

Zed SHALL stop if:

A required fixture needs unsupported grammar.
A required fixture needs product-source modification.
A fixture requires governance weakening.
A fixture requires unauthorised provider/tool invocation.
Existing golden assertions would need rewriting.
A dark rejection guard would need weakening.
Replay would require reinvocation.
An unexplained XM8 discrepancy appears.
A standing pause prohibits the proposed test.
Fixture creation expands into documentation implementation.
13. Recording Direction

Zed SHALL:

Record this addendum verbatim.
Verify the canonical fixture conventions.
Create the golden/dark/integration .chord corpus.
Create the fixture manifest and runner.
Execute all forty-four fixture scenarios.
Complete CF-AC01..AC16.
Produce CF-D01..D12.
Integrate evidence into LE-M5.
Run the mandatory LE-M5 full-unit suite once.
Reconcile XM8/M7 drift.
Record the result additively.
Return GREEN / AMBER / RED.
Request ACCEPT / HOLD / RETURN / STOP.
STOP before WS-LE closure.
14. Final Authority Determinations

D-1: A canonical WS-LE Chord language-feature fixture corpus is COMMISSIONED.

D-2: Golden, dark and integration .chord files are mandatory.

D-3: The corpus SHALL cover accepted D2 and LE-M1..M4 language capabilities.

D-4: All forty-four fixture scenarios require acceptance.

D-5: Actual production bootstrap execution is mandatory where applicable.

D-6: Governance, provenance and replay integrity remain binding.

D-7: Fixture metadata SHALL map to the documentation matrices.

D-8: Fixture completion does not automatically complete documentation requirements.

D-9: No product-source, grammar or runtime change is authorised.

D-10: The fixture corpus SHALL be reconciled with LE-M5's full-unit regression.

D-11: XM8, M7, FCQR and all standing pauses remain unchanged.

D-12: No remote push or publication authority is granted.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE CANONICAL WS-LE LANGUAGE-FEATURE CHORD FIXTURE CORPUS AS AN ADDENDUM TO LE-M5

Golden fixtures: 18 REQUIRED
Dark fixtures: 16 REQUIRED
Integration fixtures: 10 REQUIRED
Total: 44 REQUIRED
Fixture runner: MANDATORY
Production conformance: MANDATORY
Documentation mapping: MANDATORY
LE-M5: EXTENDED
WS-LE closure: RESERVED
Remote push: NOT AUTHORISED

End of Authority Addendum.

---

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01

Drafting rationale

This addendum ensures that the completed language work leaves behind a durable, executable reference corpus.

The fixtures demonstrate not only successful syntax but also the limits of the language, including immutable state, bounded iteration, governance refusal and unsupported recovery/exception handling.

They can later support documentation generation without requiring that documentation work to be absorbed into LE-M5.

The intended outcome is a tested Chord language corpus that remains useful beyond WS-LE closure.
