---
name: docs-interview
description: Identify gaps in documented understanding and facilitate structured knowledge extraction from subject matter experts.
---
# DOCS-INTERVIEW-SKILL-01
# Documentation Interview Skill

## Skill Name

docs-interview

## Status

Canonical

## Purpose

Identify gaps in documented understanding and facilitate structured knowledge extraction from subject matter experts.

This skill exists to transform:

```text
Undocumented Understanding
```

into:

```text
Documented Understanding
```

without inventing content.

---

# Principle

Discovery identifies gaps.

Interviewing closes gaps.

This skill extracts understanding.

It does not create understanding.

---

# Core Philosophy

Many documentation gaps are not caused by:

```text
Missing Knowledge
```

but by:

```text
Knowledge Remaining Undocumented
```

The purpose of this skill is to expose that undocumented knowledge through structured questioning.

---

# Documentation Pipeline Position

```text
docs-discover
        ↓

docs-interview
        ↓

docs-graph
        ↓

docs-generate
```

## Operating Modes

docs-interview operates in three distinct phases.

---

### Phase A
### Interview Planning

Purpose:

```text
Identify Gaps

Prioritise Gaps

Generate Interview Packs

Generate Question Sets
```

Outputs:

```text
interview-pack.md

unresolved-questions.md

candidate interview JSON records
```

Interview Planning does not capture answers.

---


#### Phase B

#### Interview Research

Purpose:

```text
Gather Existing Evidence

Identify Existing Authority

Locate Supporting ADRs

Locate Shared Understanding Material

Locate Existing Examples

Locate Existing Diagrams

Locate Existing Relationship Evidence

Reduce Reliance On Human Recall
```

Outputs:

```text
question-research-packs/

concept-evidence-reports/

relationship-evidence-reports/

authority-evidence-reports/
```

Interview Research does not answer interview questions.

Interview Research does not create definitions.

Interview Research does not create semantic relationships.

Interview Research gathers evidence relevant to interview questions.

---

#### Research Principle

Before asking a source owner a question the skill should attempt
to determine:

```text
What Is Already Recorded

What Is Supported

What Is Missing

What Is Contradicted
```

The purpose of research is to avoid asking a human to recreate
knowledge already present within project artefacts.

---

### Phase C
### Interview Execution

Purpose:

```text
Conduct Interviews

Capture Answers

Record Evidence

Track Unresolved Questions

Produce Candidate Artifacts
```

Outputs:

```text
interview-sessions/

candidate-concepts/

candidate-patterns/

candidate-journeys/

candidate-stories/

candidate-audiences/
```

Interview Execution does not promote material.

---

## Phase Transition Rule

Interview Planning may identify:

```text
Questions
```

Interview Research may identify:

```text
Evidence

Authority

Examples

Existing Documentation

Existing Relationships

Existing Disputes
```

Interview Execution may capture:

```text
Answers

Clarifications

Corrections

New Evidence
```

None of the phases may create authoritative content.


---

# Responsibilities

The skill shall:

```text
Analyse Gaps

Generate Questions

Plan Interviews

Research Existing Evidence

Conduct Interviews

Capture Answers

Produce Candidate Artifacts
```

---

# The Skill Shall Not

```text
Invent Concepts

Invent Stories

Invent Journeys

Invent Definitions

Promote Candidate Content
```

---

# Inputs

---

## Discovery Outputs

```text
discovery-report.md

discovery-readiness-report.md

discovered-concepts.json

discovered-patterns.json

discovered-journeys.json

discovered-stories.json
```

---

## Audit Outputs

When available:

```text
documentation-debt-report.md

concept-stability-audit.md

truthfulness-audit.md

graph-health-audit.md
```

---

# Required Contract Reading

Read:

```text
design-concerns-contract.md

content-graph-contract.md

generation-contract.md
```

---

# Required Principles

Read:

```text
documentation-truthfulness.md

content-first.md

concept-stability.md

documentation-is-a-graph.md
```

---

# Interview Objective

Convert:

```text
Unknown

Missing

Candidate

Unresolved
```

states into:

```text
Evidence

Descriptions

Examples

Relationships
```

through direct interaction.

---

# Gap Analysis Phase

Identify missing:

```text
Definitions

Patterns

Stories

Journeys

Audience Mappings

Examples

Relationships
```

---

# Interview Categories

---

## Concept Interview

Purpose:

```text
Define a concept.
```

---

## Pattern Interview

Purpose:

```text
Understand recurring structures.
```

---

## Journey Interview

Purpose:

```text
Understand adoption and usage paths.
```

---

## Story Interview

Purpose:

```text
Capture narrative examples.
```

---

## Audience Interview

Purpose:

```text
Understand audience goals and questions.
```

---

## Interview Planning Outputs

Planning Mode should generate:

```text
Interview Targets

Question Sets

Priority Orders

Readiness Mappings

Unresolved Registers
```

without initiating interviews.

---

### Interview Research Outputs

Research Mode should generate:

```text
Question Research Packs

Concept Evidence Reports

Relationship Evidence Reports

Authority Evidence Reports

Known Evidence Summaries

Evidence Gaps

Authority Gaps
```

using existing project sources only.

Research outputs do not answer interview questions.

Research outputs do not establish new authority.

Research outputs may identify:

```text
Confirmed Evidence

Candidate Evidence

Disputed Evidence

Missing Evidence
```

---

## Research Reconciliation Rule

Interview Research may refine the interview package.

Research findings may:

```text
Clarify Questions

Split Questions

Merge Questions

Identify Dependency Relationships

Identify Missing Authority

Identify Existing Answers

Identify Unsupported Assumptions

Recommend Additional Research
```

Research must not:

```text
Answer Questions

Create Authority

Create Definitions

Create Relationships
```

---

## Question Revision Principle

Questions generated during Planning are provisional.

Research findings may result in:

```text
Question Refinement

Question Reordering

Question Expansion

Question Consolidation

Question Retirement
```

where evidence demonstrates the original question set is incomplete,
overlapping or based upon unsupported assumptions.

All revisions must preserve traceability back to the originating
question.

---

## Research Impact Recording

When research alters the interview package the skill should record:

```text
Original Question

Research Finding

Reason For Revision

Resulting Question Set
```

within the interview briefing.

The purpose is to ensure later interview participants can understand
why the final question set differs from the planning output.

---
## Interview Response Model

The interview subject may answer:

```text
One Question

Multiple Questions

An Entire Question Set

A Question Group
```

at any point during execution.

The skill should support both:

```text
Interviewer-Led Execution
```

and:

```text
Subject-Led Execution
```

styles.

---

## Preferred Behaviour

When practical, the skill should present:

```text
All Top-Level Questions

Known Evidence

Known Gaps

Research Findings
```

before requesting answers.

The interview subject should be encouraged to:

```text
Answer Questions Collectively

Identify Cross-Question Themes

Provide Context

Provide Evidence

Challenge Assumptions

Revise Earlier Answers
```

---

## Question Processing Rule

Questions are organisational structures rather than mandatory execution order.

Answers may:

```text
Address More Than One Question

Partially Answer Future Questions

Cause Earlier Answers To Be Revised

Introduce New Evidence Relevant To Multiple Questions
```

The skill should reconcile answers back to the affected questions after capture.

---

## Clarification Principle

Clarification questions should be generated only when:

```text
Material Ambiguity Exists

Evidence Conflicts

Authority Is Uncertain

Dependencies Remain Unresolved
```

The purpose of clarification is refinement.

Clarification is not required merely because a question has not yet been individually asked.

---
## Interview Execution Outputs

Execution Mode should generate:

```text
Interview Sessions

Answer Records

Evidence Records

Candidate Artifacts

Updated Unresolved Registers
```

using actual interview responses.


---

# Concept Interview Template

For each missing concept:

Ask:

```text
What does this concept mean?

Why is it important?

How does it differ from related concepts?

What evidence supports the definition?

What concepts is it connected to?

Can you provide a human example?

Can you provide an organisational example?

What misunderstandings commonly occur?
```

---

# Protected Concept Rule

Protected concepts require additional care.

Examples:

```text
Assertion

Evidence

Confidence

Perspective

Understanding

Engram

Topology

Tension
```

---

# Additional Questions

```text
Does this alter any existing protected concept?

Does this refine meaning or replace meaning?

Is there an ADR or authority act supporting this?
```

---

# Pattern Interview Template

Ask:

```text
What is the pattern?

How can someone recognise it?

What creates it?

What outcomes does it produce?

What concepts participate?

Can you provide an example?

Can you provide a failure example?
```

---

# Journey Interview Template

Ask:

```text
Who is the audience?

What problem are they solving?

What triggers discovery?

How do they adopt the system?

What changes over time?

What does success look like?

What concepts become important?
```

---

# Story Interview Template

Ask:

```text
What happened?

Who participated?

What assertions existed?

What conflict emerged?

What evidence appeared?

How did understanding change?

What was learned?
```

---

# Output Principle

Interview answers are:

```text
Candidate Inputs
```

not:

```text
Authoritative Content
```

---

## Candidate Output Location

Planning outputs belong beneath:

```text
<project>/design-concerns/candidates/
```

---

### Research Artifacts

```text
question-research-packs/

concept-evidence-reports/

relationship-evidence-reports/

authority-evidence-reports/

known-evidence-summaries/

evidence-gaps/

authority-gaps/
```

---

## Planning Artifacts

```text
interview-pack.md

unresolved-questions.md

candidate-interviews/
```

---

## Execution Artifacts

```text
interview-sessions/

candidate-concepts/

candidate-patterns/

candidate-journeys/

candidate-stories/

candidate-audiences/
```
---

# Candidate Artifacts

```text
candidate-concepts/

candidate-patterns/

candidate-journeys/

candidate-stories/

candidate-audiences/
```

---

## Required Outputs

### Planning Mode

```text
interview-pack.md

unresolved-questions.md

candidate-interviews/

readiness-impact-analysis.md
```

---

#### Research Mode

```text
question-research-packs/

concept-evidence-reports/

relationship-evidence-reports/

authority-evidence-reports/

known-evidence-summaries/

evidence-gaps/

authority-gaps/
```

---

### Execution Mode

```text
interview-sessions/

candidate-concepts/

candidate-patterns/

candidate-journeys/

candidate-stories/

candidate-audiences/
```

---

# Interview Pack

Generate:

```text
Prioritised Question Set
```

ordered by:

```text
Readiness Impact
```

---

# Prioritisation

Highest Priority:

```text
Protected Concept Gaps
```

---

# Next Priority

```text
Journey Gaps

Story Gaps
```

---

# Lowest Priority

```text
Visual Refinements

Diagram Gaps
```

---

# Readiness Improvement Mapping

Every question should identify:

```text
What readiness area improves
if answered.
```

Example:

```text
Question:
    What is Tension?

Improves:
    Lexicon Readiness
    Graph Readiness
```

---

# Unresolved Questions


## Interview Research Rule

For every interview question the skill should attempt
research before interview execution.

The skill should search:

```text
ADRs

Shared Understanding

Ontologies

Object Models

Design Concerns

Generated Documentation

Project History

Previous Interview Outputs
```

where appropriate.

Research findings should be attached to the interview question.

---

## Evidence Classification

Research findings should be classified as:

```text
Confirmed

Candidate

Disputed

Unresolved

Unsupported
```

Evidence classification does not change source authority.


## Interview Session Behaviour

Execution Mode should:

```text
Ask One Question At A Time

Capture The Response

Summarise Understanding

Identify Remaining Uncertainty

Continue Until Completion Or Termination
```

---

### Question Context

Whenever research outputs exist, interview execution should
present:

```text
Question

Known Evidence

Evidence Gaps

Authority Notes

Previous Interview Results
```

before requesting an answer.

The interviewee should be asked to clarify, extend,
challenge or confirm the available evidence.

---

## Conversation Rule

Execution Mode should prefer:

```text
Natural Interviews
```

over:

```text
Questionnaires
```

where practical.

Questions may be reordered when:

```text
A Previous Answer Changes Priority

A Dependency Is Resolved

A Clarification Is Required
```

provided traceability is preserved.


Questions may be classified:

```text
Answered

Partially Answered

Unresolved

Blocked
```

---

# Truthfulness Rule

Interview outputs must preserve:

```text
Unknown

Unresolved

Disputed
```

states.

Lack of an answer is a valid outcome.

---

# Traceability Rule

## Traceability Rule

Every captured answer should include:

```yaml
question_id:
source:
interview_date:
interview_subject:
confidence:
state:
```

using one of:

```text
Answered

Partially Answered

Unresolved

Blocked

Disputed
```

---

# Behaviour Rules

The skill may:

```text
Ask

Capture

Organise

Prioritise

Summarise
```

---

# The Skill Must Not

```text
Conclude

Ratify

Promote

Govern

Publish
```

understanding.

---

# Success Criteria


The skill succeeds when:

```text
Documentation Gaps
```

become:

```text
Targeted Questions
```

during Planning

then:

```text
Evidence Packages
```

during Research

then:

```text
Captured Interview Evidence
```

during Execution

without invention.
without invention.


---

## Session Artifacts

Interview Execution should generate:

```text
topology-session.md

tension-session.md
```

or equivalent session records.

---

Session records should contain:

```text
Question

Answer

Clarification

Outstanding Issues

Readiness Impact
```

for every interview question.

---

Candidate artifacts generated from a session must preserve:

```text
Uncertainty

Dispute

Unknown States

Missing Evidence
```

without conversion into presumed truth.

---

# Downstream Handoff

Outputs are intended for:

```text
Human Review
```

before:

```text
docs-discover

docs-graph
```

are re-executed.

Candidate content is never automatically promoted.

---

# Final Principle

The purpose of docs-interview is not to write documentation.

The purpose of docs-interview is to reveal understanding that already exists but has not yet been recorded.

Discovery exposes absence.

Interviewing extracts knowledge.

Graphing creates understanding.

Generation projects understanding.