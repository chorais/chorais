# ECOS-E-FC-002 — Future Concern Directive: Abyss / Memory Boundary Assessment

*Authority content recorded 2026-11-05. This file is a programme record of
an authority directive; it was not authored by the executor.*

---

FUTURE CONCERN DIRECTIVE

DIRECTIVE ID: ECOS-E-FC-002

Title: Abyss / Memory Boundary Assessment

Status: OPEN

Classification: Future Concern

Authority: figurativelycthulhu

Primary Consumers: ECOS-E:7, ECOS-E:8

Origin: Observations arising from ECOS-E:4 and ECOS-E:5

Consumer Placement Rationale (recorded by authority)

FC-002 is placed as a consumer of ECOS-E:7 and ECOS-E:8, not ECOS-E:6.
ECOS-E:6 is already carrying:

- Reference AI Providers
- ADR-0102 §13
- ADR-0068
- PR-1 / PR-2 / PR-3
- CED-10 / CED-11 / CED-12
- FC-001 Configuration & Admissibility

whereas the Abyss question emerged out of the Memory track and is
fundamentally asking:

> How does Abyss relate to the Memory Provider family?

which only becomes answerable after ECOS-E:7 and ECOS-E:8 have completed.

Context

ECOS-E:4 and ECOS-E:5 established a Memory Provider family characterised
by:

Provider · Storage Targets · Spaces · Retrieval · Mutation · Persistence ·
Replay · Composition

using evidence from:

Redis · SQLite · PostgreSQL · pgvector · S3 · Qdrant · mem0 · Platform
Memory Backends

The programme has not yet determined how Abyss relates to this family.

Concern Statement

Determine whether Abyss is:

- A Memory Provider
- A Composite Memory System
- A Knowledge Substrate
- A Distinct Provider Family
- Or another class of system

The burden is comparison and classification.

The burden is not redesign.

Discovery Questions

**DQ-A1 — Problem Domain**
Determine what problem Abyss solves. Compare against:

- Memory Recall
- Persistence
- Knowledge Preservation
- Narrative Continuity
- Historical State

**DQ-A2 — Content Unit**
Determine what the primary Abyss content unit is. Compare with Memory
Provider content:

- Memory Entries
- Points
- Rows
- Objects
- Documents

Evaluate whether Abyss operates at a different semantic scale.

**DQ-A3 — Overlap**
Determine what overlap exists between Memory Providers and Abyss,
including:

- Persistence
- Storage
- Retrieval
- Replay
- Embedding Usage
- Audit

**DQ-A4 — Directional Relationship**
Determine whether:

- Abyss consumes Memory Providers
- Memory Providers consume Abyss
- Or the two systems remain peers sharing common substrates

**DQ-A5 — Shared Infrastructure**
Evaluate shared infrastructure. Examples:

- Filesystem
- Azure Blob Storage
- S3
- SQLite
- Object Storage

Determine:

- Which similarities are substrate similarities
- Which similarities are semantic similarities

Explicit Non-Decisions

This directive does not authorise:

- Abyss Architecture
- Memory Architecture Changes
- New Provider Families
- ADR Modifications
- Concern Resolution

The objective is evidence.

Expected Outcome

A documented answer to:

> How does Abyss relate to the Memory Provider family established by
> ECOS-E:4 and ECOS-E:5?

Closure Condition

This concern may be considered resolved when the programme can explain
whether Abyss belongs:

Inside · Above · Beside · Or Outside

the Memory Provider family — with evidence rather than assumption.

Authority Sequencing Recommendation (recorded)

Close ECOS-E:5

↓

Commission ECOS-E:7

↓

Carry FC-002 as an inherited future concern

↓

Evaluate FC-002 after ECOS-E:7 and before final Memory-track validation
(ECOS-E:8)