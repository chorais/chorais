AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02
ADDENDUM-03
Pathfinder Validation Fixtures, Query Grammar & Error Contract

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02
Status: ACTIVE ADDENDUM
Classification: Pathfinder Verification Corpus

1. Purpose

The Authority records that Pathfinder is intended to prove:

Discovery

Traversal

Relationship Awareness

Collection Awareness


as operational capabilities.

The purpose of this addendum is to define:

Fixture Data

Validation Scenarios

Query Examples

Filter Examples

Error Semantics

Compatibility Requirements


while allowing the executor to refine the exact implementation details through:

ADRs

Shared Understanding

Registry Families

Knowledge Fabric Doctrine


where appropriate.

2. Fixture Data Principle

The Authority intentionally specifies:

Fixture Meaning


rather than:

Fixture Encoding.


The executor shall choose the final:

Assertion Structures

Relationships

Collections

Metadata Fields


provided they reflect the required concepts.

3. Pathfinder Canonical Fixture Set
PF-FIX-1
Governance Knowledge Cluster

Assertions concerning:

Authority

Governance

Approval

Review

Challenge


Relationships:

Supports

Challenges

Derives


Collections:

Governance Collection

PF-FIX-2
Climate Knowledge Cluster

Assertions concerning:

Climate

Economics

Policy

Infrastructure

Insurance


Relationships:

Supports

Contradicts

Corroborates


Collections:

Climate Collection

PF-FIX-3
Health Knowledge Cluster

Assertions concerning:

Disease

Microorganisms

Medicine

Treatment

Outcomes


Relationships:

Supports

Derives

Challenges


Collections:

Health Collection

PF-FIX-4
Registry Knowledge Cluster

Assertions concerning:

Families

Registries

Capabilities

Routing

Identity


Collections:

Registry Collection

4. Query Examples

The following become canonical Pathfinder examples.

Q-1
Goal-Oriented Discovery
discover
goal="governance"


Expectation:

Returns governance-relevant items

with explanation.

Q-2
Collection-Constrained Discovery
discover
goal="authority"
collection="governance"


Expectation:

Results constrained
to collection scope.

Q-3
Exact Traversal
traverse
from="assertion-X"
depth=2


Expectation:

Path returned

Traversal reasoning provided.

Q-4
Relationship Query
relationships
target="assertion-X"
relationship="contradicts"


Expectation:

Conflict relationships returned.

Q-5
Explanation Query
explain
session="PF-SESSION-ID"


Expectation:

Discovery rationale reconstructed.

5. Filter Examples

The following filters shall be exercised.

F-1

Collection Filter

collection=governance

F-2

Relationship Filter

relationship=supports

F-3

State Filter

status=active

F-4

Lineage Filter

origin=registry

F-5

Confidence Filter

confidence-family=...

F-6

Perspective Filter

perspective=...

F-7

Lens Filter

lens=...

6. Query Grammar

The Authority intentionally does not mandate syntax.

The executor shall review:

ADRs

Registry Contracts

Shared Understanding

Existing CLI conventions


and determine the final query grammar.

However every query must be representable as:

Target

Goal

Filters

Scope

Traversal Parameters


conceptually.

7. Error Contract

Silent failure is prohibited.

Every failure must classify.

PF-E100

Unknown Collection

PF-E101

Unknown Relationship

PF-E102

Unknown Assertion

PF-E103

Traversal Failure

PF-E104

Invalid Filter

PF-E105

Invalid Query

PF-E106

Unsupported Query Combination

PF-E107

Scope Violation

PF-E108

Governance Refusal

PF-E109

Replay Failure

8. No-Result Contract

Important distinction:

No Results Found


is:

Valid Completion


not:

Failure.


The runtime shall return:

Search Completed

No Matching Results

Explanation


and remain replayable.

PF-NR1

Zero Matches

PF-NR2

Zero Traversal Paths

PF-NR3

Zero Relationship Matches

PF-NR4

Collection Exists But No Match


All valid outcomes.

---

# 9. Compatibility Rules

Pathfinder must remain compatible with:

```text
RegistryHub

RTM

CEM

Accepted Families

Accepted Contract Classes

Accepted Replay Doctrine


No Pathfinder operation may:

Invent Registry Meaning

Rewrite Registry Meaning

Override Registry Meaning

10. Evidence Requirements

Every fixture must produce:

Discovery Evidence

Traversal Evidence

Explanation Evidence

Replay Evidence


and where applicable:

Failure Evidence

No-Result Evidence

11. Acceptance Additions
AC-WSG-PF17

Canonical fixture corpus exercised.

AC-WSG-PF18

Canonical query corpus exercised.

AC-WSG-PF19

Canonical filter corpus exercised.

AC-WSG-PF20

Error contract exercised.

AC-WSG-PF21

No-result contract exercised.

AC-WSG-PF22

Independent reviewer can explain:

Why a discovery succeeded

Why a discovery failed

Why nothing was found


using evidence alone.

12. Authority Observation

The strongest Pathfinder test is not:

Finding Things.


The strongest Pathfinder test is:

Finding Nothing


and still being able to explain:

Why.


A mature discovery system must be able to justify:

Presence

and

Absence


with equal rigour.

13. Authority Intent

The canonical Pathfinder corpus should become:

Validation Asset

Documentation Asset

Teaching Asset

Developer Asset

Operator Asset


in the same way that:

EX-CONF

EX-EXCH

EX-LENS-101


became canonical for WS‑G.

The resulting examples should make Pathfinder behaviour understandable to future developers and operators without requiring deep familiarity with the underlying implementation.
