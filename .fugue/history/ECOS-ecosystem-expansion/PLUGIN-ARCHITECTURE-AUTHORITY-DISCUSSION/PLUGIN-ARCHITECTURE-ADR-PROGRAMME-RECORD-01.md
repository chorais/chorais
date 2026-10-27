# PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01

**Status:** Authority Programme Record  
**Programme:** ECOS Ecosystem Expansion  
**Area:** Plugin Architecture  
**Purpose:** Establish the authoritative ADR programme structure, sequencing, boundaries and accepted evidence position following completion of the Plugin Architecture Authority Discussion series and the ECOS-E Preparatory Evidence Review.

---

# 1. Context

Six authority discussion topics were completed to establish shared understanding of future plugin architecture direction.

Following completion of those discussions an evidence review was commissioned and executed against:

```text
Current Runtime Estate

Registry Architecture

Discovery Mechanisms

Resolution Pipeline

Trust Systems

Scheduling Systems

Chord Language
```

The purpose of that review was to determine:

```text
Architectural Alignment

Blast Radius

Implementation Complexity

ADR Boundaries

Chord Impact

ECOS-E Readiness
```

The review is complete.

No ADRs have yet been commissioned.

This record establishes the intended ADR programme prior to ADR drafting.

---

# 2. Inputs

## Shared Understanding Documents

```text
PLUGIN-IDENTITY-SHARED-UNDERSTANDING-01

CAPABILITY-VOCABULARY-AND-DEPENDENCIES-
SHARED-UNDERSTANDING-01

RESOURCES-AND-EXPOSURE-
SHARED-UNDERSTANDING-01

PROVENANCE-TRUST-AND-INTEGRITY-
SHARED-UNDERSTANDING-01

RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-
SHARED-UNDERSTANDING-01

CANDIDATE-SETS-AND-QUERY-SURFACES-
SHARED-UNDERSTANDING-01
```

---

## Evidence Review

```text
D1 Executive Summary

D2 Topic-by-Topic Review

D3 Blast Radius Matrix

D4 Chord Impact Matrix

D5 ADR Recommendation Matrix

D6 Implementation Sequence Proposal

D7 ECOS-E Readiness Assessment
```

---

# 3. Accepted Programme Findings

The following findings are accepted as the starting position for ADR drafting.

---

## PF-1

Plugin Architecture discussion series is complete.

The six shared-understanding documents represent the current authority position.

---

## PF-2

The evidence review broadly validated the architectural direction.

The review did not identify any architectural contradiction requiring discussion restart.

---

## PF-3

The current estate already contains significant supporting structures.

Examples include:

```text
Discovery

Selection

Resolution

Admission

Scheduling

Trust

Provenance

Namespace Families

Registry Infrastructure
```

The primary work is formalisation and extension rather than wholesale replacement.

---

## PF-4

Candidate Sets are validated as a legitimate runtime concept.

The review identified internal candidate-set-like structures already present within provider-selection workflows.

Candidate Sets therefore represent formalisation of an existing pattern rather than invention of an entirely new concept.

---

## PF-5

The majority of the proposed architecture can be achieved without introducing new Chord grammar.

Current preference remains:

```text
Runtime First

↓

Existing Chord Extension

↓

New Grammar
```

---

## PF-6

Chord query surfaces are a distinct concern.

Query-language evolution shall remain separate from runtime architecture.

---

## PF-7

Plugin Identity is foundational.

Identity decisions influence:

```text
Capabilities

Resources

Selection

Resolution

Provenance

Trust

Replay

Candidate Ordering
```

Identity therefore becomes the first ADR concern.

---

## PF-8

The current FB-3 fabrication behaviour requires explicit architectural disposition.

The review identified a tension between:

```text
Resolution Failure

and

Resolution Fabrication
```

No determination is made by this programme record.

The matter shall be addressed within the ADR process.

---

## PF-9

ECOS-E is considered ready to proceed.

However:

```text
Capability Authoring

Identity Authoring

Mechanism Expansion
```

should remain aligned with the Plugin Architecture ADR programme to avoid duplicate-mechanism creation.

---

# 4. Topic To ADR Mapping

## Topic 1

### Shared Understanding

```text
PLUGIN-IDENTITY
```

### ADR

```text
ADR-A
Plugin Distribution, Manifest & Identity
```

---

## Topic 2

### Shared Understanding

```text
CAPABILITY-VOCABULARY-AND-DEPENDENCIES
```

### ADR

```text
ADR-B
Capability & Trait Architecture
```

---

## Topic 3

### Shared Understanding

```text
RESOURCES-AND-EXPOSURE
```

### ADR

```text
ADR-C
Resource Architecture
```

---

## Topic 4

### Shared Understanding

```text
PROVENANCE-TRUST-AND-INTEGRITY
```

### ADR

```text
ADR-E
Provenance, Trust & Integrity Surfaces
```

---

## Topic 5

### Shared Understanding

```text
RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION
```

### ADR

```text
ADR-D
Resolution, Selection, Admission
& Candidate Set Runtime Model
```

---

## Topic 6

### Shared Understanding

```text
CANDIDATE-SETS-AND-QUERY-SURFACES
```

### ADR

```text
ADR-F
Chord Query Surfaces
& Collection Semantics
```

---

# 5. ADR Programme Structure

## ADR-A

### Plugin Distribution, Manifest & Identity

Defines:

```text
Plugin

Distribution

Manifest

Identity

Version

Deployment

Registry Relationship

Hydration
```

Foundational ADR.

---

## ADR-B

### Capability & Trait Architecture

Defines:

```text
Capability Model

Trait Model

Capability Dependencies

Matching Semantics

Capability Vocabulary

Capability Registration
```

---

## ADR-C

### Resource Architecture

Defines:

```text
Resources

Observation

Measurement

Availability

Resource Federation

Resource Freshness

Resource Filtering
```

---

## ADR-D

### Resolution, Selection, Admission & Candidate Sets

Defines:

```text
Matching

Candidate Sets

Selection

Resolution

Admission

Scheduling Interfaces

Selection Policies

Resolution Outcomes
```

---

## ADR-E

### Provenance, Trust & Integrity

Defines:

```text
Provenance

Trust

Integrity

Governance Consequences

Integrity Events

Publisher Identity

Replay Under Current Trust
```

---

## ADR-F

### Chord Query Surfaces & Collection Semantics

Defines:

```text
Query Surfaces

Collection Semantics

Query Operators

Candidate Set Visibility

Developer-Facing Language Features
```

---

# 6. ADR Ordering

The following ordering is adopted as the preferred authoring sequence.

```text
ADR-A
        ↓
ADR-B  ||  ADR-C
        ↓
ADR-D
        ↓
ADR-E
        ↓
ADR-F
```

---

## Rationale

### ADR-A First

Identity is consumed by all later ADRs.

---

### ADR-B And ADR-C Parallel

Capabilities and Resources remain separate architectural concerns.

Neither should collapse into the other.

---

### ADR-D After B/C

The pipeline consumes:

```text
Capabilities

Resources
```

as inputs.

Candidate Sets are therefore specified against stable matching inputs.

---

### ADR-E After D

Trust and provenance integrate into pipeline stages.

Pipeline structure should be stabilised first.

---

### ADR-F Last

Query surfaces should emerge from stable runtime concepts.

Language design should follow runtime design.

---

# 7. ADR Boundaries

The following principles are adopted.

---

## BR-1

Identity remains separate from:

```text
Capabilities

Resources

Queries
```

---

## BR-2

Capability architecture remains separate from resource architecture.

---

## BR-3

Runtime architecture remains separate from language architecture.

---

## BR-4

Candidate Sets are primarily a runtime concern.

They are not assumed to be a language feature.

---

## BR-5

Provenance, Trust, Integrity and Governance remain distinct concepts.

No ADR may collapse them into a unified abstraction.

---

# 8. Resolution Fabrication Position

No final determination has been made.

Current authority position:

```text
Resolution Success

Resolution Failure

Resolution Fabrication
```

remain open architectural possibilities.

Future ADR work should evaluate:

```text
Policy Driven Behaviour

Development Posture

Federated Posture

Production Posture

Governance Consequences
```

rather than assuming a globally hard-coded result.

No outcome is pre-selected by this record.

---

# 9. Relationship To ECOS-E

Current position:

```text
ADR Programme

and

ECOS-E
```

may progress in parallel.

---

## Constraint

ECOS-E should avoid introducing:

```text
Alternative Capability Systems

Alternative Resource Systems

Alternative Identity Systems

Alternative Resolution Systems
```

while ADRs remain under development.

---

# 10. Outcome

The authority discussion phase is considered complete.

The evidence review phase is considered complete.

The Plugin Architecture programme now transitions into:

```text
ADR Authoring
```

beginning with:

```text
ADR-A
Plugin Distribution, Manifest & Identity
```

No implementation authority is granted by this record.

This record establishes:

```text
ADR Boundaries

ADR Ordering

Accepted Findings

Programme Structure
```

for the Plugin Architecture ADR programme.
