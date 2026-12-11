AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02
ADDENDUM-04
Pathfinder Query Plans, Filter Composition, Expected Results & Developer Diagnostics

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02
Status: ACTIVE ADDENDUM
Classification: Discovery Explainability & Debuggability

1. Purpose

The Authority records that Pathfinder must not operate as:

A Black Box Search.


A user, operator or developer must be able to inspect:

Input

↓

Candidate Set

↓

Filter Application

↓

Traversal Decisions

↓

Result Set


when required.

This applies equally to:

Success

No Results

Failure


outcomes.

2. Execution Plan Requirement

Every Pathfinder command shall be capable of emitting an:

Execution Plan


view.

The plan is an explanation layer.

It is not a replay replacement.

EP-1
Request Context

Example:

Goal:
governance

Scope:
collection=governance

Relationship:
supports

Depth:
2

EP-2
Candidate Set

Example:

42 candidates discovered

17 candidates in scope

6 candidates after relationship filter

EP-3
Traversal Decisions

Example:

Path A accepted

Path B rejected
(no supported relationship)

Path C truncated
(depth limit reached)

EP-4
Final Output

Example:

3 results returned

2 supporting paths

1 contradictory path

3. Query Syntax Examples

The Authority defines examples, not mandatory syntax.

The executor may refine syntax to align with:

ADRs

Registry Definitions

Command Conventions

Shared Understanding


provided semantics remain equivalent.

Simple Goal Query
pathfinder discover
goal="governance"

Collection-Constrained Query
pathfinder discover
goal="authority"
collection="governance"

Relationship-Constrained Query
pathfinder relationships
target="assertion-X"
relationship="supports"

Depth-Constrained Traversal
pathfinder traverse
from="assertion-X"
depth=3

Family-Constrained Query
pathfinder discover
family="AUTHORITY"
goal="capability"

4. Filter Composition Examples

The Authority requires composition testing.

FP-1

Collection + Relationship

collection=governance

relationship=supports


Expected:

Intersection


not union.

FP-2

Collection + Confidence

collection=governance

confidence-family=...


Expected:

Filtered candidate set


with explanation.

FP-3

Lineage + Relationship

origin=registry

relationship=contradicts


Expected:

Contradictory registry-derived results.

FP-4

Perspective + Lens

perspective=historical

lens=preservation


Expected:

Discovery constrained
by both.

5. Canonical Expected Outputs
PF-CS1
Governance Discovery

Input:

goal=governance


Expected Output:

Governance-relevant records returned

Discovery explanation present

Replay identifier present

PF-CS2
Relationship Discovery

Input:

target=assertion-X


Expected Output:

Relationship graph returned

Relationship explanations present

Lineage visible

PF-CS3
Collection Discovery

Input:

collection=health


Expected Output:

Only collection-scoped items

Collection explanation visible

PF-CS4
Contradiction Discovery

Input:

relationship=contradicts


Expected Output:

Contradictions returned

Contradiction reason visible

PF-CS5
Open Exploration

Input:

seed=concept-z


Expected Output:

Expanded discovery set

Exploration rationale visible

6. No-Result Expectations

No-result outcomes are valid completions.

NR-1

Unknown Match

Input:

goal="nonexistent-subject"


Expected Output:

Success

No Results

Explanation

NR-2

Valid Collection, No Matches

Input:

collection=health

goal="governance"


Expected Output:

Collection Located

Zero Results

Explanation

NR-3

Traversal Dead End

Input:

depth=5


Expected Output:

Traversal Completed

No Further Paths

Explanation

7. Error Expectations

Every failure must classify.

PF-E100

Unknown Collection

Expected:

Typed Error

Replayable

PF-E101

Unknown Relationship

Expected:

Typed Error

Replayable

PF-E102

Unknown Assertion

Expected:

Typed Error

Replayable

PF-E103

Traversal Failure

Expected:

Typed Error

Traversal Context Preserved

PF-E104

Invalid Filter

Expected:

Typed Error

Filter Explanation

PF-E105

Invalid Query

Expected:

Typed Error

Query Explanation

PF-E106

Unsupported Query Combination

Expected:

Typed Error

Combination Explanation

PF-E107

Scope Violation

Expected:

Typed Error

Scope Explanation

PF-E108

Governance Refusal

Expected:

Typed Error

Governance Record

PF-E109

Replay Failure

Expected:

Typed Error

Replay Context

8. Developer Diagnostic Requirement

Every Pathfinder operation shall be capable of exposing:

Request

Candidate Set

Filters Applied

Traversal Decisions

Output


for debugging.

This may be:

Explain Mode

Debug Mode

Plan Mode


or equivalent.

The implementation is free to choose.

9. Acceptance Additions
AC-WSG-PF23

Execution plan visible.

AC-WSG-PF24

Candidate-set reduction visible.

AC-WSG-PF25

Filter interactions visible.

AC-WSG-PF26

No-result outcomes explainable.

AC-WSG-PF27

Error outcomes explainable.

AC-WSG-PF28

Independent developer can reconstruct why a result appeared or did not appear.

10. Authority Observation

A mature Pathfinder capability should be able to explain:

Why something was found


and:

Why something was not found


with equal rigour.

If successful, Pathfinder becomes not merely:

A Discovery Surface.


It becomes:

An Explainable Discovery Surface.


which is substantially more valuable to operators, developers, auditors and future autonomous systems.
