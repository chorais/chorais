# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-BLOCK-SCOPE-AND-PRIMITIVE-ADMISSIBILITY-ASSESSMENT-COMMISSION-01

Chord Block Grammar, Nested Scope, Primitive Admissibility, Execution Semantics and ECOS Completion Concern

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Classification: Evidence-only grammar and language-contract assessment
Execution model: FM-M7 Fugue-Fast
Successor programme: ECOS, final allocation to be determined
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
WS-LE LE-M0 Language and Iteration Assessment.
LE-M1 Computed Indexing Acceptance.
LE-M2 Immutable define Publication Acceptance.
LE-M3 for each and with Acceptance.
LE-M4 Model A′ ERROR-Stage Acceptance.
LE-M5 Final Integration Acceptance.
WS-7 Error Taxonomy, Governance and Replay Contracts.
Applicable XM8, M7, FCQR and standing-pause instruments.
1. Purpose

The Authority commissions a bounded investigation of Chord's block constructs and the primitives permitted within them.

The assessment SHALL establish:

Every currently recognised block construct.
Its accepted grammar.
Its lexical and execution scope.
Which Chord primitives may appear inside it.
Which combinations parse.
Which combinations lower successfully.
Which combinations materialise.
Which combinations execute.
Which combinations intentionally fail closed.
Which restrictions are architectural versus incidental.
Whether nested blocks preserve coherent semantics.
Which inconsistencies require future ECOS remediation.

The assessment SHALL NOT change grammar or runtime behaviour.

2. Mandatory Block Inventory

Zed SHALL inventory all block-bearing constructs, including:

Block	Required investigation
Scena	Top-level execution scope and declarations
Stage	Stage-kind-dependent body admissibility
if	Conditional branch body
else	Alternative branch body
for each	Iteration body
with	Persona-scoped invocation body
on_error	Determine whether transition-only or block-bearing
ERROR stage	Governed error-disposition body
as	Stage-kind or invocation-scoped body
Parallel qualifier	Determine whether block-bearing or execution qualifier
Persona	Declaration/configuration scope
Chorus	Collective configuration scope
Assembly	Membership and node configuration
Memory	Memory declaration/configuration scope
Provider	Provider declaration/configuration scope

Zed SHALL also discover any additional block constructs defined by the current grammar.

No construct may be omitted merely because it is not currently executable.

3. Primitive Inventory

The assessment SHALL inventory all Chord statements, directives and executable primitives.

At minimum:

Tool invocation.
Persona invocation.
Provider/model invocation.
Memory operations.
let.
define.
if.
else.
for each.
with.
on_error.
goto.
when.
Stage transitions.
uses.
strategy.
as.
Parallel invocation.
Typed expressions.
WS-3 references.
Literal indexing.
Computed indexing.
Error-context references.
Publication references.
Configuration directives.
Return/output declarations, where implemented.

Additional primitives discovered in the grammar SHALL be included.

4. Mandatory Block × Primitive Matrix

The central deliverable SHALL be a complete matrix.

Required classification

Each block/primitive intersection SHALL receive one of:

P: Parses.
L: Lowers into AST/FileIR.
E: Survives EffectiveIR.
M: Materialises into canonical Scena.
X: Executes through the accepted runtime.
R: REJECTED-LOUD.
U: Unsupported by grammar.
D: Deferred/reserved.
C: Conditional on stage kind, scope or governance.

These classifications are cumulative where applicable.

Example structure
Block	Tool	Memory	let	define	if	for each	with	on_error
Stage	Assess	Assess	Assess	Assess	Assess	Assess	Assess	Assess
if	Assess	Assess	Assess	Assess	Assess	Assess	Assess	Assess
else	Assess	Assess	Assess	Assess	Assess	Assess	Assess	Assess
for each	Assess	Assess	Assess	Assess	Assess	Assess	Assess	Assess
with	Assess	Assess	Assess	Assess	Assess	Assess	Assess	Assess
ERROR stage	Assess	Assess	Assess	Assess	Assess	Assess	Assess	Assess

Zed SHALL replace every assessment placeholder with evidence.

The matrix SHALL distinguish syntactic admissibility from executable capability.

5. Scope and Binding Semantics

For each block, Zed SHALL establish:

Lexical scope boundary.
Parent-scope visibility.
Child-scope visibility.
Immutable binding rules.
Shadowing rules.
Publication eligibility.
Current-item availability.
Persona-context availability.
Error-context availability.
WS-3 reference availability.
Evaluation order.
Execution order.
Parallelism eligibility.
Journal evidence.
Replay behaviour.
Mandatory preservation
let remains immutable.
define remains single-assignment.
No mutable global state.
No implicit parallelism.
No second resolver.
No second evaluator.
No second scheduler.
6. Error-Handling Block Assessment

The assessment SHALL specifically determine whether on_error is:

A transition directive.
A block-bearing handler.
A stage-level routing declaration.
A construct with different semantics in different contexts.

The existing WS-7 and LE-M4 contract treats on_error as a stage transition.

The assessment SHALL preserve that distinction.

Required investigation
Can on_error appear inside if?
Can it appear inside else?
Can it appear inside for each?
Can it appear inside with?
Can it appear inside ERROR-stage bodies?
Can it appear in nested stage constructs?
How is it ordered relative to goto and when?
What happens when multiple error transitions exist?
Future compatibility

The assessment SHALL preserve the architectural reservation that future try/catch/finally is finer-grained lexical handling, not a replacement for on_error.

Existing valid Chord files SHALL not require rewriting.

7. Memory and Side-Effect Assessment

Memory requires special treatment because a syntactically valid operation may have side effects.

Zed SHALL distinguish:

Memory declaration.
Memory read.
Memory write.
Memory binding.
Memory publication.
Tool-mediated memory access.
Configuration-only memory references.

For each block, determine:

Grammar acceptance.
Runtime execution.
Governance admission.
Side-effect authority.
Replay semantics.
Failure behaviour.

No new memory-write authority is granted.

8. Nested Block Composition

The assessment SHALL cover representative nesting combinations:

if inside stage.
else inside stage.
if inside for each.
for each inside if.
Nested for each.
with inside for each.
for each inside with.
if inside with.
define inside nested blocks.
ERROR-stage declarations and transitions.
on_error within conditional or iteration bodies.

For each, determine whether the construct:

Parses.
Lowers.
Materialises.
Executes.
Preserves governance.
Preserves evidence.
Fails explicitly.

The assessment SHALL NOT assume that nested syntax implies nested execution support.

9. Required Analytical Fixtures
BLOCK-F01..F20
Fixture	Required evidence
F01	Complete block inventory
F02	Complete primitive inventory
F03	Stage-kind body matrix
F04	if body admissibility
F05	else body admissibility
F06	for each body admissibility
F07	with body admissibility
F08	ERROR-stage body admissibility
F09	on_error placement
F10	goto/when placement
F11	let scope
F12	define publication restrictions
F13	Tool invocation placement
F14	Memory operation placement
F15	Persona/provider invocation placement
F16	Nested block composition
F17	Governance and refusal
F18	Journal and replay
F19	REJECTED-LOUD and unsupported syntax
F20	Future ECOS remediation classification

These may use read-only inspection, existing tests and deterministic analytical probes.

10. Acceptance Gates
BLOCK-AC01..AC20
Gate	Required result
AC01	Grammar baseline verified
AC02	All block constructs inventoried
AC03	All primitives inventoried
AC04	Complete block × primitive matrix
AC05	Parse/lower/materialise/execute distinguished
AC06	Stage-kind restrictions established
AC07	Lexical scope rules established
AC08	Publication restrictions established
AC09	with/for each compatibility assessed
AC10	on_error placement established
AC11	goto/when restrictions established
AC12	Memory/side-effect rules established
AC13	Nested block semantics assessed
AC14	Governance/refusal preserved
AC15	Journal/replay implications established
AC16	REJECTED-LOUD classifications verified
AC17	Intentional versus incidental gaps separated
AC18	Future ECOS remediation candidates prioritised
AC19	No behavioural implementation performed
AC20	Final concern recommendation returned

20/20 evidenced assessments required.

A gate may PASS by demonstrating that a construct is unsupported or intentionally prohibited.

11. Future ECOS Concern

The Authority directs Zed to prepare a future concern provisionally designated:

RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY

Concern purpose

Ensure that Chord's block and primitive admissibility contracts become coherent, documented and deliberately governed before completion of the ECOS programme.

Required classification

Each finding SHALL be classified:

INTENTIONAL RESTRICTION: Preserve unless separately overturned.
IMPLEMENTATION GAP: Accepted syntax lacks expected execution.
GRAMMAR INCONSISTENCY: Similar scopes admit incompatible forms without justification.
BINDING GAP: Reference/scope carriage is incomplete.
EVIDENCE GAP: Execution is not sufficiently attributable.
GOVERNANCE GAP: Admission or security semantics are unclear.
DOCUMENTATION GAP: Accepted behaviour is not adequately explained.
Deadline

The concern SHALL be scheduled for resolution no later than ECOS programme completion.

This is a programme-level remediation target, not authority to change the language immediately.

Existing concern relationship

The assessment SHALL reconcile the new concern with:

R-31: Branch-body goto/when/on_error exclusion.

Avoid duplicate or competing concern ownership.

R-31 may become a linked sub-concern, but its status SHALL not be silently changed.

12. Required Deliverables

BLOCK-D01: Opening Baseline and Grammar Inventory.

BLOCK-D02: Complete Block Construct Register.

BLOCK-D03: Complete Primitive Register.

BLOCK-D04: Block × Primitive Admissibility Matrix.

BLOCK-D05: Stage-Kind and Nested-Scope Analysis.

BLOCK-D06: Binding and Publication Semantics.

BLOCK-D07: Error-Handling and Transition Placement.

BLOCK-D08: Memory and Side-Effect Analysis.

BLOCK-D09: Governance and Replay Assessment.

BLOCK-D10: BLOCK-F01..F20 Evidence.

BLOCK-D11: BLOCK-AC01..AC20 Matrix.

BLOCK-D12: Future ECOS Concern and Remediation Register.

BLOCK-D13: Prioritised Successor Recommendation.

13. Scope Restrictions

This commission authorises analysis only.

It SHALL NOT authorise:

Grammar/parser modification.
AST/IR/runtime changes.
New block semantics.
New primitive execution.
New memory writes.
New handler execution.
try/catch/finally implementation.
Recovery/restart.
XM8 re-freeze.
M7 re-pin.
FCQR status mutation.
Standing-pause release.
Documentation-content generation.
Remote push.

Concern registration SHALL be additive and subject to the existing FCQR governance rules.

14. Recording Direction

Zed SHALL:

Record this commission verbatim.
Verify the current baseline.
Inventory every block construct.
Inventory every primitive.
Construct the complete admissibility matrix.
Execute BLOCK-F01..F20.
Complete BLOCK-AC01..AC20.
Produce BLOCK-D01..D13.
Prepare the future ECOS concern.
Reconcile it with R-31.
Record findings additively.
Return GREEN / AMBER / RED.
Request ACCEPT / HOLD / RETURN / STOP.
STOP before behavioural remediation or WS-LE closure.
15. Final Authority Determinations

D-1: Chord block and primitive admissibility assessment is COMMISSIONED.

D-2: Every block and primitive SHALL be inventoried.

D-3: A complete block × primitive matrix is mandatory.

D-4: Parsing, lowering, materialisation and execution SHALL be distinguished.

D-5: Lexical scope, publication and memory semantics SHALL be assessed.

D-6: on_error, goto and when placement SHALL be reconciled.

D-7: Existing WS-7 governance and replay contracts remain binding.

D-8: R-31 SHALL be linked without silent status mutation.

D-9: A future ECOS concern SHALL be prepared for resolution by programme completion.

D-10: No language or runtime implementation is authorised.

D-11: XM8, M7, FCQR and all thirteen standing pauses remain binding.

D-12: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE CHORD BLOCK-SCOPE AND PRIMITIVE-ADMISSIBILITY ANALYSIS WITH FUTURE ECOS REMEDIATION CONCERN

Assessment: AUTHORISED
Block × primitive matrix: MANDATORY
R-31 reconciliation: MANDATORY
Future ECOS concern: REQUIRED
Remediation deadline: BY ECOS PROGRAMME COMPLETION
Behavioural implementation: NOT AUTHORISED
WS-LE closure: RESERVED
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Authority Instrument.

---

Drafting rationale

This assessment addresses a potential structural weakness in Chord: inconsistent primitive availability across blocks.

It does not assume every primitive should be permitted everywhere. Some restrictions are essential for determinism, governance and evidence integrity.

Instead, it requires the restrictions to become explicit, justified and testable, with any genuine inconsistencies assigned to a future ECOS remediation concern.

The intended outcome is a coherent Chord block model by ECOS completion, without reopening the completed WS-LE implementation milestones.
