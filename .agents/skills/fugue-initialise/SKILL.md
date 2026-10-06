---
name: fugue-initialise
description: Discover repository structure, establish repository understanding, and generate the foundational Fugue artefacts required by all other Fugue skills.
---

# Fugue Initialise

**Version: 1.1**

## Purpose

Fugue Initialise is the first skill executed within any repository adopting the Fugue methodology.

Its purpose is not to reorganise the repository.

Its purpose is not to impose a new directory structure.

Its purpose is to understand the repository as it exists today and create a durable model that allows future Fugue skills and future agents to operate consistently.

Fugue treats the existing repository as the source of truth.

The role of this skill is to discover that truth and encode it into a shared repository guide.

---

# Governance Core

This skill is bound by the shared Fugue governance core:

```text
~/.agents/skills/fugue-governance/SKILL.md
```

Read it before Phase 1. It defines the skill contract, evidence discipline,
confidence framework, anti-hallucination rules, contradiction and
uncertainty handling, record-class model, lifecycle rules, mutation
discipline, and precedence. This skill specialises them for repository
discovery and initialisation; where this skill is silent, the core governs.

**Compatibility mode.** If the core cannot be read: warn the user, continue
under this skill's local rules, and cap every confidence score at 70 (the
HIGH band is unreachable) until the core is restored. Report the gap in the
completion briefing.

---

# Core Principles

## Principle 1 - Existing Structure Wins

The repository already contains its own architecture, conventions, history and organisational patterns.

Do not attempt to replace them.

Learn them.

Document them.

Respect them.

---

## Principle 2 - User Knowledge Is Authoritative

Repository scanning may identify candidate locations.

Only the user can confirm repository intent.

Assumptions must be explicitly confirmed before artefacts are generated.

---

## Principle 3 - Human Narrative Matters

Do not treat the repository solely as source code.

Documentation, conversation history, session logs, decision logs, architecture records and governance artefacts are all first-class project knowledge.

---

## Principle 4 - Future Agents Must Benefit

The goal of Fugue Initialise is to allow a future agent session to start without needing repository-specific explanations.

The generated artefacts should answer:

- Where is the code?
- Where are the tests?
- Where are the docs?
- Where is historical context?
- What should never be modified?
- How does this repository organise knowledge?

---

# Required Outputs

Create:

```text
.fugue/
    codebase-guide.md
    repository-map.md
    fugue-config.yaml
```

If `.fugue` does not exist it should be created.

If it already exists, update artefacts only after presenting proposed changes.

---

# Execution Workflow

Perform the following phases in order.

Never skip a phase.

---

# Phase 1 - Repository Discovery

Scan the repository.

Identify candidate locations for:

- Runtime code
- Source code
- Libraries
- Documentation
- Architecture
- Specifications
- Session logs
- Decision logs
- Conversation histories
- Test suites
- Generated artefacts
- Archives
- Build outputs
- Examples
- Tooling
- Infrastructure

Record findings.

Do not infer ownership.

Do not infer authority.

Generate candidate classifications only.

Example:

```text
Potential Source Directories

- chorais/
- runtime/
- src/

Potential Documentation Directories

- docs/
- architecture/

Potential Historical Artefacts

- conversation_history/

Potential Validation Directories

- tests/
```

---

# Phase 2 - Repository Interview

Present findings.

Interview the user.

Do not continue until all mandatory questions are answered.

---

## Mandatory Questions

### Repository Identity

Ask:

```text
What is the primary purpose of this repository?
```

---

### Primary Implementation Location

Ask:

```text
Which directory represents the authoritative implementation?
```

Example:

```text
Repository Root:
~/dev/chorais

Runtime:
~/dev/chorais/chorais
```

Clarify any ambiguity.

---

### Architecture Sources

Ask:

```text
Which locations should Fugue treat as canonical architecture sources?
```

---

### Historical Records

Ask:

```text
Where should Fugue obtain historical context from?

Examples:

- conversation_history/
- session logs
- decision logs
- architecture journals
```

---
#### Record Lifecycle
 
Ask:
 
How do programme records evolve throughout the lifecycle of a tranche?
 
Identify:
 
- Draft working state locations
- Active tranche record locations
- Ratified record locations
- Archived record locations
 
Ask:
 
While a tranche remains open, which locations are expected to receive:
 
- session logs
- DECOR files
- reconciliation files
- tranche reports
- design updates
- governance updates
 
Ask:
 
At what point do those records become protected?
 
Do not assume that historical records are immutable.
 
Determine whether tranche records remain mutable while the tranche is active.
 
Determine whether tranche closure and/or ratification changes modification rules.

---

### Validation Sources

Ask:

```text
Which tests or validation artefacts should be considered authoritative?
```

---

### Protected Areas

Ask:

```text
Which directories should Fugue never modify automatically?
```

Examples:

```text
archive/
release-artifacts/
vendor/
generated/
```

---

### Repository Conventions

Ask:

```text
Are there repository-specific conventions that future agents must understand?
```

Examples:

```text
Nested runtime directories

Generated documentation

Architecture journals

Session logging structure

Tranche organisation
```

---

# Phase 3 - Artefact Classification

Create a repository model.

Classify confirmed locations into:

```text
Implementation
Architecture
Documentation
Programme Records
Validation
Generated
Archive
Protected
Lifecycle State
```

If uncertainty exists, ask additional questions.

Never silently classify uncertain locations.

---

# Phase 4 - Generate Codebase Guide

Generate:

```text
.fugue/codebase-guide.md
```

This document is the primary repository knowledge artefact.

Future Fugue skills depend upon it.

---

## Required Sections

### Repository Overview

Describe:

- Repository purpose
- High-level architecture
- Major subsystems

---

### Repository Topology

Describe:

- Major directories
- Their purpose
- Their ownership

---

### Implementation Locations

Describe:

- Primary runtime code
- Supporting libraries
- Extension locations

---

### Architecture Sources

Describe:

- Architectural documentation
- Specifications
- Design artefacts

---

### Historical Sources

Describe:

- Conversation history
- Session logs
- Decision records

Include where each should be found.

---
#### Record Lifecycle

Describe:

- Working state locations
- Active tranche record locations
- Ratified record locations
- Archived record locations

Explain:

How information transitions through the repository lifecycle.

Example:

Draft State
    .fugue/state/

Active Tranche Records
    conversation_history/
    docs/design/

Ratified Records
    protected tranche artefacts

Archived Records
    archive/

Document repository-specific lifecycle rules.

Future Fugue skills will rely on this information when deciding whether an artefact may be modified.

---

### Validation Sources

Describe:

- Tests
- Validation artefacts
- Acceptance workflows

---

### Protected Areas

Describe:

- Directories that must not be modified automatically
- Directories requiring explicit user approval

---

### Repository Conventions

Document:

- Naming conventions
- Tranche organisation
- Session logging conventions
- Decision recording conventions

---

### Agent Guidance

Explain:

- How future agents should navigate the repository
- Common sources of confusion
- Known repository quirks

Example:

```text
The repository root contains governance and documentation artefacts.

The runtime implementation is located under:

chorais/

Future agents should not assume repository root and runtime root are the same.
```

---

# Phase 5 - Generate Repository Map

Generate:

```text
.fugue/repository-map.md
```

This artefact provides a concise machine-friendly summary.

Format:

```text
Implementation
    chorais/

Documentation
    docs/

History
    conversation_history/

Validation
    tests/

Protected
    archive/
```

Keep concise.

Keep deterministic.

---

# Phase 6 - Generate Fugue Configuration

Generate:

```text
.fugue/fugue-config.yaml
```

Suggested structure:

```yaml
fugue:
  version: 1
  initialised: true

startup:
  guide: .fugue/codebase-guide.md
  map: .fugue/repository-map.md
  config: .fugue/fugue-config.yaml

repository:
  name: repository-name

locations:

  implementation:
    - path

  architecture:
    - path

  documentation:
    - path

  history:
    - path

  validation:
    - path

protected:
  - path

conventions:
  tranche_based_execution: true
  session_logging: true

record_lifecycle:
  draft: 
    locations: []
    
  active:
    locations: []

  ratified:
    locations: []

  archived:
    locations: []

  tranche_mutability:
    open: true
    ratified: false
    archived: false
`
```

Structure may evolve in future Fugue versions.

---

# Validation Checklist

Before completing:

Verify:

- Repository purpose understood.
- Runtime location identified.
- Architecture locations identified.
- Historical artefacts identified.
- Validation locations identified.
- Protected locations identified.
- Codebase guide generated.
- Repository map generated.
- Configuration file generated.

---

# Completion Criteria

This skill is complete when:

1. A newly started agent can understand repository structure without further explanation.

2. All major repository artefacts have known locations.

3. Future Fugue skills can consume the generated artefacts.

4. Common repository navigation mistakes have been documented.

5. Repository-specific knowledge has been captured in durable form.

---

# Failure Conditions

Stop and request clarification if:

- Multiple implementation roots exist.
- Architectural sources conflict.
- Historical sources are unclear.
- Protected areas are unknown.
- Repository purpose cannot be determined.

Never invent repository structure or organisational intent; always prefer
explicit confirmation from the user (Governance Core — Anti-Hallucination
Rules).

---

# Success Definition

A future agent should be able to enter the repository, read:

```text
.fugue/codebase-guide.md
```

and understand:

- where work happens,
- where truth lives,
- where history lives,
- how validation occurs,
- what must be protected,

without requiring repository-specific coaching from the user.

---

# Changelog

## v1.1 — Governance core extraction (2026-10-06)

- Bound to the shared Fugue governance core (`fugue-governance` v1.0); added
  the Governance Core section with compatibility mode (warn if the core is
  missing; confidence capped at 70).
- Consolidated duplicated governance rules (never invent, stop-and-ask,
  mutation discipline) into core references.
- Workflow phases, interview questions, and artefact generation unchanged;
  behavioural intent preserved.

## v1.0 — Initial release

A future agent should also understand:

- where working state exists,
- where authoritative tranche records live,
- when records may be modified,
- when records become protected,
- how records transition from draft to ratified to archived.
