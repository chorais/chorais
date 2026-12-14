AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Authority Commission: Level-S Timeout Authoring, Controlled Chord Parser Regeneration and End-to-End Semantic Fidelity

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Concern: RC-WS4-6
Future-concern destination: FCQR Stream G
Classification: Narrow language implementation and conformance commission
Status: DRAFT FOR ISSUE
Implementation authority: Bounded, effective upon formal issue

1. Purpose

The Authority commissions the smallest coherent language change required to make existing Level-S timeout behaviour authorable through Chord.

The commission addresses the inability to express timeout clauses directly on:

> wait
> aggregate

The existing Level-I > parallel timeout ... authoring and execution semantics SHALL remain unchanged.

Primary objective

A Chord-authored Level-S timeout SHALL survive grammar, parsing, AST construction, EffectiveIR, materialisation and runtime execution, producing the same timeout behaviour already established through the WS-4 runtime coordinator.

This is a language-carriage correction, not a runtime redesign.

2. Binding Implementation Order

The Authority mandates the following sequence.

Verify the existing parser and language baseline.
Inspect scripts/rebuild_chord_parser.sh.
Preserve current parser and AST implementation.
Amend Chord.g4.
Align spec/chord.ebnf to the amended G4.
Verify G4/EBNF semantic equivalence.
Execute the canonical parser rebuild script.
Reconcile generated output and preserved AST behaviour.
Implement the minimum AST and IR carriage changes.
Validate runtime consumption.
Execute complete regression and preservation checks.

G4 is the first authoritative language-change point.

The EBNF SHALL be aligned to the accepted G4 amendment.

The Executor SHALL NOT implement the change by editing EBNF first and attempting to derive G4 afterwards.

3. Pre-Implementation Baseline Gate

Before modifying any language file, Zed SHALL establish:

3.1 Repository baseline

Record:

Git branch and HEAD.
Working-tree status.
Current XM8 manifest digest.
Current parser-generation artefacts.
Current AST implementation digest.
Current grammar and EBNF digests.
Existing parser and language test results.
3.2 Existing AST modifications

The Executor SHALL inspect:

chord/parser/ast.py

and determine:

Which portions are generated.
Which portions are manually maintained.
Which previously accepted commissions modified the file.
Whether those modifications are currently present.
Which tests establish their accepted behaviour.
Whether regeneration can overwrite or alter them.
3.3 Baseline preservation

Before executing the rebuild, Zed SHALL preserve an independently verifiable copy of the current accepted AST implementation.

The preservation copy must be outside the rebuild script's potential overwrite and cleanup scope.

A backup created by the rebuild script SHALL NOT be the sole preservation mechanism.

Gate LST-0

No grammar modification may begin until the baseline and AST preservation assessment are complete.

4. Rebuild Script Verification

The mandated rebuild mechanism is:

scripts/rebuild_chord_parser.sh

The Executor SHALL inspect the script before execution.

4.1 Required inspection

Determine:

Inputs consumed.
Generated files.
Files overwritten.
Backup behaviour.
Backup location.
Cleanup behaviour.
Parser-generator version requirements.
Environment dependencies.
Whether ast.py is modified.
Whether manually maintained code is preserved.
Whether repeated rebuilds produce identical output.

The Executor SHALL record these findings.

4.2 Script authority

The Authority authorises use of the existing canonical rebuild script.

The Executor SHALL NOT:

Replace it with an ad hoc parser-generation command.
Manually regenerate only selected parser files.
Silently modify the rebuild script.
Delete previous AST customisations.
Treat successful script exit as sufficient evidence of correctness.

If the script requires modification to preserve accepted AST behaviour, Zed SHALL stop and return for a narrow Authority amendment.

4.3 Backup requirement

The Executor SHALL verify that the preserved AST baseline remains recoverable after the rebuild.

The script's own backup, if present, SHALL be inspected and compared against the independent baseline.

No assumption is made that the script currently performs a complete or safe backup.

5. G4-First Language Amendment
5.1 Permitted grammar scope

The Authority authorises a narrowly scoped amendment to:

chord/grammar/Chord.g4

Limited to allowing the existing timeout clause on the Level-S join qualifiers:

scenaWaitQualifier
scenaAggregateQualifier

The existing timeout vocabulary SHALL be reused.

No new timeout tokens are authorised.

5.2 Semantic requirements

The amended grammar SHALL preserve:

Existing wait-target syntax.
Existing aggregate syntax.
Existing parallel timeout syntax.
Existing strategy syntax.
Existing stage qualifier behaviour.
Existing error behaviour for malformed declarations.

The amendment SHALL NOT introduce general multi-qualifier composition.

5.3 Negative scope

The commission does not authorise:

> deterministic plus > parallel composition.
Lowercase strategy all changes.
Parenthesised QUORUM(2).
Level-I NAMED redesign.
Barrier semantics changes.
New scheduling strategies.

These remain governed by their existing dispositions.

6. EBNF Equivalence

Following the G4 amendment, Zed SHALL update:

spec/chord.ebnf

to express the same accepted language semantics.

6.1 Equivalence requirements

The Executor SHALL demonstrate:

Every newly accepted G4 form has an equivalent EBNF production.
Existing accepted forms remain represented.
Optional timeout placement is equivalent.
Duration syntax is equivalent.
Timeout modes are equivalent.
No additional unintended language form is introduced.
No previously accepted form is removed.
6.2 Equivalence evidence

The Executor SHALL produce a G4-to-EBNF correspondence matrix.

G4 production	EBNF production	Semantic equivalence	Test evidence
scenaWaitQualifier	Corresponding wait production	Required	Required
scenaAggregateQualifier	Corresponding aggregate production	Required	Required
Existing timeout clause	Existing timeout production	Preserved	Required
Existing parallel qualifier	Existing parallel production	Unchanged	Required
Gate LST-1

Parser regeneration SHALL NOT begin until G4/EBNF equivalence has been verified.

7. Controlled Parser Regeneration

The Executor SHALL regenerate the parser using:

bash scripts/rebuild_chord_parser.sh


This command is the mandated rebuild entry point. Its exact effects must first be established under §4.

7.1 Generated output

Zed SHALL:

Record the generated-file inventory.
Compare generated output against the baseline.
Attribute each changed file.
Identify unexpected changes.
Confirm generated parser files correspond to the amended G4.
Verify that no unrelated grammar behaviour changed.
7.2 AST preservation

After regeneration, the Executor SHALL compare:

Pre-rebuild ast.py.
Script-produced backup, if any.
Post-rebuild ast.py.

The comparison SHALL establish that all previously accepted AST behaviour remains present.

Mandatory rule

A successful parser rebuild SHALL NOT be accepted if it removes, overwrites or disables previously accepted AST implementation.

If previous modifications are lost, Zed SHALL:

Stop further implementation.
Preserve the generated state and evidence.
Identify the lost behaviour.
Restore the accepted implementation only through an authorised and attributable correction.
Re-run the affected historical regression tests.

No silent restoration or manual patching is permitted.

7.3 Idempotence

Where supported by the existing script, Zed SHALL demonstrate that a second rebuild from the same inputs produces no unexplained output differences.

If the script is non-idempotent, the cause and impact must be documented and referred for Authority consideration.

Gate LST-2

Parser regeneration is accepted only when:

Generated files are attributable.
Existing AST behaviour is preserved.
No unexplained output changes remain.
Applicable parser tests pass.
8. AST and EffectiveIR Carriage

The Authority authorises only the minimum changes necessary to carry Level-S timeout semantics.

8.1 AST

The Executor MAY extend the existing wait and aggregate qualifier AST representations to retain:

timeout_ms
timeout_mode

Existing AST fields and constructors SHALL remain compatible unless a change is explicitly justified.

8.2 IR

The Executor SHALL consume the existing StageIR timeout fields wherever possible.

No new EffectiveIR timeout schema is authorised.

8.3 EffectiveIR builder

The Executor MAY modify the relevant extraction and carriage logic only where the existing implementation cannot preserve the newly authored timeout.

Changes SHALL remain confined to the Level-S wait and aggregate qualifier pathways.

8.4 Materialisation

chorais/scena/ast.py MAY be modified only to carry the newly authored timeout into the already-established Level-S runtime contract.

The existing runtime timeout implementation SHALL be reused.

Mandatory rule

No newly admitted Chord timeout form may reach runtime materialisation without an operational consumer.

9. Runtime Boundary

The WS-4 runtime coordinator remains authoritative.

The commission SHALL NOT introduce:

A second scheduler.
A new timeout engine.
New cancellation semantics.
New join strategies.
New governance pathways.
New provenance mechanisms.
New replay mechanisms.

Existing continue, partial and freeze behaviour SHALL be preserved.

The language change must expose existing runtime capability, not redefine it.

10. Tree-Sitter Alignment

The Executor SHALL assess and update the corresponding grammar in:

tree-sitter-chord/grammar.js

only to the extent necessary to represent the accepted Level-S timeout syntax.

The change SHALL preserve the existing Chord/tree-sitter compatibility contract.

Required evidence:

Equivalent accepted forms.
Equivalent rejected forms where applicable.
Tree-sitter parse success.
No unrelated grammar drift.
Existing tree-sitter regression results.
Separate repository baseline and change attribution.

Any tree-sitter grammar regeneration or compatibility procedure SHALL follow that repository's existing authoritative build process.

11. Acceptance Test Matrix
11.1 Positive language tests
ID	Scenario	Required result
LST-01	Existing > wait A, B	Parses unchanged
LST-02	Existing > aggregate	Parses unchanged
LST-03	> wait A, B timeout 500ms continue	Parses
LST-04	> wait A timeout 1s partial	Parses
LST-05	> wait A timeout 1s freeze	Parses
LST-06	> aggregate timeout 500ms continue	Parses
LST-07	> aggregate timeout 1s partial	Parses
LST-08	> aggregate timeout 1s freeze	Parses
LST-09	Existing > parallel timeout 1s continue	Parses unchanged
LST-10	Existing strategy forms	Parse unchanged

The examples are proposed acceptance forms. The exact placement of the timeout clause SHALL be fixed by the amended G4 and mirrored in EBNF.

11.2 Structural tests
ID	Requirement
LST-11	Timeout survives parser AST
LST-12	Timeout survives IR construction
LST-13	Timeout survives EffectiveIR
LST-14	IR-to-Chord raising preserves timeout
LST-15	Raised source re-parses equivalently
LST-16	Materialisation carries timeout into Level-S stage configuration
LST-17	Existing timeout-free forms remain unchanged
LST-18	G4 and EBNF equivalence demonstrated
11.3 Runtime tests
ID	Scenario	Required behaviour
LST-19	Level-S continue timeout	Existing participant deadline behaviour
LST-20	Level-S partial timeout	Successful subset returned
LST-21	Level-S freeze timeout	Explicit timeout failure
LST-22	Late participant completion	No post-join result mutation
LST-23	Host timeout tighter than authored timeout	Host limit wins
LST-24	Governance refusal during Level-S execution	Refusal before subprocess start
LST-25	Repeated execution	Deterministic join evidence
LST-26	Existing Level-I timeout	No behavioural regression
11.4 Negative tests
ID	Scenario	Required behaviour
LST-27	Invalid duration	Explicit parse/validation failure
LST-28	Invalid timeout mode	Explicit failure
LST-29	Timeout without required duration	Explicit failure
LST-30	Unknown wait target	Existing loud failure
LST-31	Zero-deferral wait	Existing RC-WS4-2 correction preserved
LST-32	Unsupported qualifier combination	Existing refusal preserved
LST-33	Parenthesised QUORUM(2)	Remains unsupported
LST-34	Previously accepted AST behaviour	All relevant tests remain green
12. AST Preservation Acceptance Gate

This is a separate mandatory gate.

LST-AST-1: Baseline
Pre-rebuild AST digest recorded.
Existing AST modifications identified.
Relevant historical tests identified.
Independent backup verified.
LST-AST-2: Rebuild
Canonical rebuild script executed.
Script backup inspected.
Generated output inventory recorded.
No unexpected AST changes.
LST-AST-3: Reconciliation
Previously accepted AST modifications remain present.
Existing AST tests pass.
New timeout fields are correctly represented.
No unrelated constructor or visitor behaviour changed.
Any restoration is separately attributable.
LST-AST-4: Final verification
Full parser regression passes.
AST regression passes.
IR and EffectiveIR regression passes.
Chord raising/round-trip tests pass.

Failure of any mandatory AST preservation requirement blocks acceptance.

13. XM8 and Frozen-Surface Preservation

The commission SHALL identify all affected pinned files before modification.

At minimum, assess:

Chord.g4
spec/chord.ebnf
Generated parser artefacts.
chord/parser/ast.py
chord/ir/builder.py
chord/ir/effective_builder.py
chorais/scena/ast.py

For each affected pinned file, record:

Original digest.
Authorised change.
Resulting digest.
Associated tests.
Required re-freeze action.
Evidence reference.

The Executor SHALL NOT modify the XM8 lockdown manifest.

A separate Authority re-freeze act remains mandatory.

14. Explicit Exclusions

The commission SHALL NOT authorise:

General grammar restructuring.
Multi-qualifier composition.
New strategy syntax.
New timeout modes.
New scheduling semantics.
New runtime scheduler.
New parser-generation machinery.
Unrelated AST refactoring.
General EffectiveIR redesign.
System Probe modification.
Persona or cluster execution.
MCP or Lattice integration.
WS-4 reopening.
WS-5 opening.
XM8 re-freeze execution.
15. Stop Conditions

The Executor SHALL stop and return to the Authority if:

ST-01: The rebuild script requires modification.

ST-02: Previously accepted AST behaviour is lost.

ST-03: Generated parser changes exceed the accepted grammar amendment.

ST-04: G4 and EBNF cannot be reconciled.

ST-05: A new EffectiveIR schema is required.

ST-06: Runtime consumption requires changes outside the accepted Level-S timeout pathway.

ST-07: Tree-sitter alignment requires unrelated grammar changes.

ST-08: A pinned surface cannot be modified under the applicable freeze authority.

ST-09: Existing parser or AST regressions cannot be resolved within scope.

ST-10: The implementation changes existing Level-I timeout semantics.

ST-11: The implementation introduces silent carriage without runtime consumption.

ST-12: Any standing pause prohibits the proposed activity.

No technical necessity SHALL be interpreted as additional Authority permission.

16. Required Deliverables

D1: Baseline and AST Preservation Assessment.

D2: Rebuild Script Inspection Report.

D3: G4-First Grammar Amendment Report.

D4: G4/EBNF Equivalence Matrix.

D5: Parser Regeneration and AST Reconciliation Report.

D6: AST and EffectiveIR Carriage Report.

D7: Tree-Sitter Alignment Report.

D8: Chord-to-Runtime Timeout Traceability Matrix.

D9: Acceptance Test Results, LST-01..LST-34.

D10: Regression Assessment.

D11: XM8 Freeze-Digest Ledger and Re-freeze Request.

D12: RC-WS4-6 Closure Assessment.

D13: Authority Completion Recommendation.

17. Completion Gates

Gate G1: Language Fidelity

The accepted Level-S timeout forms parse and preserve their declared semantics.

Gate G2: Parser Integrity

The canonical rebuild script has been used and previously accepted AST behaviour remains intact.

Gate G3: Contract Equivalence

G4, EBNF and tree-sitter representations are aligned.

Gate G4: Runtime Consumption

Level-S timeouts execute through the existing coordinator.

Gate G5: Regression

Existing language, runtime and System Probe tests remain passing.

Gate G6: Preservation

All modified pinned surfaces are reconciled and a re-freeze request is prepared.

Gate G7: Evidence

Every accepted timeout form has source-to-runtime traceability.

Gate G8: Future Concern

RC-WS4-6 is assessed against its original acceptance requirements.

18. Closure and Recording

The Executor SHALL NOT independently close RC-WS4-6.

On successful implementation, Zed SHALL recommend:

RC-WS4-6: RESOLVED, CLOSURE RECOMMENDED.

The Authority SHALL separately determine:

Implementation acceptance.
XM8 re-freeze.
RC-WS4-6 closure.
Any future language-evolution work.

The originating WS-4 closure remains unchanged.

19. Final Authority Direction

The Authority commissions the narrow Level-S timeout language-realisation activity.

The Executor SHALL:

Treat G4 as the first language-change point.
Align EBNF to the amended G4.
Use scripts/rebuild_chord_parser.sh.
Preserve and reconcile all existing AST modifications.
Reuse existing StageIR timeout fields.
Reuse the existing WS-4 runtime coordinator.
Preserve tree-sitter compatibility.
Demonstrate full Chord-to-runtime semantic fidelity.
Prepare the required preservation evidence.
Return the completed implementation for Authority acceptance.

No wider language evolution is authorised.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01
Classification: BOUNDED LANGUAGE IMPLEMENTATION
Parser rebuild: scripts/rebuild_chord_parser.sh MANDATORY
G4/EBNF order: G4 FIRST, EBNF SECOND
AST preservation: MANDATORY ACCEPTANCE GATE
XM8 re-freeze: SEPARATE AUTHORITY ACT
RC-WS4-6 closure: RESERVED

End of Commission.
