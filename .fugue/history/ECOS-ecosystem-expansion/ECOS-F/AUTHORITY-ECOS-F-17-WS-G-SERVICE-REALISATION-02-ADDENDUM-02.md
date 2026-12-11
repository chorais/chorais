AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02
ADDENDUM-02
Pathfinder Validation Corpus, Command Contracts, Versioning & Failure Semantics

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02
Status: ACTIVE ADDENDUM
Classification: Pathfinder Validation & Operational Semantics

1. Purpose

The Authority records that Pathfinder is the first stewardship service whose primary responsibility is:

Discovery.


Unlike RegistryHub:

RegistryHub
=
Meaning Stewardship


Pathfinder must answer:

How is knowledge found?

Why was it found?

Why was this path preferred?


This addendum defines:

Canonical Scenarios

Command Contracts

Versioning Rules

Failure Behaviour

No-Result Behaviour

Compatibility Rules


before implementation begins.

2. Pathfinder Command Contracts

The following contracts become the evaluation targets.

These are:

Behaviour Contracts


not implementation requirements.

pathfinder discover

Input:

Goal

Optional Scope

Optional Collection

Optional Filters


Output:

Discovery Session

Discovery Result Set

Discovery Explanation


Must answer:

Why was this result returned?

pathfinder traverse

Input:

Starting Node

Traversal Constraints

Relationship Filters


Output:

Traversal Path

Traversal Explanation

Path End State


Must answer:

Why did traversal continue?

pathfinder explore

Input:

Seed Concept

Optional Scope


Output:

Exploration Session

Discovered Nodes

Discovery Rationale


Must answer:

What was newly discovered?

pathfinder collections

Input:

Collection Identity

Collection Filters


Output:

Collection Scope

Matching Records

Collection Explanation

pathfinder relationships

Input:

Node

Relationship Filters


Output:

Supports

Contradicts

Corroborates

Derives

Challenges


Must answer:

Why does the relationship matter?

pathfinder explain

Input:

Discovery Session ID

Traversal ID

Result ID


Output:

Discovery Explanation

Traversal Explanation

Decision Trace


Must answer:

How was the result obtained?

3. Versioning Rules

The Authority requires all Pathfinder surfaces to be version-aware.

VR-1

Discovery Sessions

Must record:

Discovery Version

Runtime Version

Registry Revision

VR-2

Traversal Runs

Must record:

Traversal Version

Relationship Interpretation Version

VR-3

Collection Scopes

Must record:

Collection Version

Scope Version

VR-4

Explanations

Must identify:

Which Version
generated the answer.

4. Compatibility Rules

Pathfinder must remain compatible with:

Accepted RegistryHub Pattern

Accepted Registry Revisions

Accepted RTM Entries

Accepted CEM Entries


No Pathfinder operation may:

Invent Registry Meaning.

5. Canonical Discovery Scenarios
PF-CS1
Directed Discovery

Question:

Find records relevant to governance.


Goal:

Discovery With Explicit Intent.

PF-CS2
Relationship Discovery

Question:

Find everything related
to assertion X.


Goal:

Relationship-aware traversal.

PF-CS3
Collection Discovery

Question:

Find everything
inside Collection Y.


Goal:

Collection-constrained discovery.

PF-CS4
Contradiction Discovery

Question:

Find records
which disagree.


Goal:

Conflict-aware discovery.

PF-CS5
Open Exploration

Question:

Starting with concept Z,
what else is relevant?


Goal:

Exploratory discovery.

6. Discovery Influence Scenarios

These directly address:

CF-LRV2-1

Discovery Influence Differential

PF-DI1

Discovery Disabled

PF-DI2

Discovery Enabled

Compare:

Understanding Quality

Candidate Formation

Governance Visibility


and determine whether discovery changes outcomes.

7. Relationship Influence Scenarios

These directly address:

CF-LRV2-2

Relationship Influence Differential

PF-RI1

Relationship Blind

PF-RI2

Relationship Aware

Compare:

Discovery

Traversal

Understanding


and determine whether relationship knowledge changes results.

8. Failure Semantics

The Authority explicitly prohibits:

Silent Failure.


Every failure must classify.

PF-F1

Invalid Discovery Request

Result:

Typed Refusal

PF-F2

Invalid Traversal

Result:

Traversal Refusal

PF-F3

Unknown Collection

Result:

Structured Failure

PF-F4

Unknown Relationship

Result:

Structured Failure

9. No-Items-Found Completion

The Authority explicitly records:

No Results Found


is:

A Valid Completion State.


Not a failure.

The result must contain:

Search Completed

No Matching Results

Search Explanation


and remain replayable.

10. Pathfinder Evidence Matrix

Produce:

PF-E1

Discovery Evidence Matrix

Scenario	Discovery ID	Replay	Outcome
PF-E2

Traversal Evidence Matrix

Traversal	Reason	Replay	Classification
PF-E3

Failure Evidence Matrix

Failure	Classification	Replay	Resolution
11. Pathfinder Exit Criteria

Phase‑2 may only be recommended:

COMPLETE · ACCEPTED


when:

All Commands Defined

All Scenarios Executed

Discovery Influence Classified

Relationship Influence Classified

Versioning Rules Verified

Compatibility Rules Verified

Failure Behaviour Verified

No-Result Behaviour Verified


and:

AC-WSG-PF1 .. PF16

TD-WSG-PF1 .. PF10


are satisfied.

12. Authority Observation

The most important Pathfinder outcome is not:

Finding Things.


It is:

Explaining
why they were found.


Pathfinder therefore stands or falls on:

Discovery Explainability


rather than retrieval performance.

13. Authority Intent

A successful Pathfinder programme will establish that:

Discovery

Traversal

Relationship Awareness

Collection Awareness


are not merely lookup operations.

They are first-class parts of:

Operational Understanding.


and can therefore be stewarded, replayed, governed and explained like every other accepted capability in the platform.
