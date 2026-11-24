# AUTHORITY DETERMINATION
## AD-DEMO-AL3-OPEN-01

**Programme:** DEMO-ALIGNMENT

**Tranche:** DEMO-AL:3 Runtime Alignment

**Predecessor Tranches:**
- DEMO-AL:1 Surface Alignment — CLOSED
- DEMO-AL:2 Narrative Alignment — CLOSED
- DEMO-AL:4 Capability Alignment — CLOSED
- DPI-WP-1 Governance & Provenance — CLOSED

**Authority Basis:**
- AD-DEMO-AL1-CLOSURE-01
- AD-DEMO-AL2-CLOSURE-01
- AD-AL4-CLOSE-01
- DA-P1 Truthfulness
- FM-M7 Fugue-Fast Methodology

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Tranche Opening

The Authority hereby opens:

```text
DEMO-AL:3
Runtime Alignment
```

The tranche is active immediately upon issue.

---

# 2. Mandate

The previous tranches established:

```text
Truthful Surface
Truthful Narrative
Truthful Capability
Governance & Provenance
```

Runtime Alignment establishes:

```text
Truthful Execution
```

The governing question becomes:

> Does every demonstrated capability execute through the same runtime
> pathway that the platform claims it executes through?

The objective is not feature creation.

The objective is correspondence between:

```text
Demonstration

Narrative

Capability

Runtime Reality
```

---

# 3. Executive Principle

The controlling AL:3 principle is:

```text
Demonstrated
=
Executed
```

A capability is not runtime-aligned merely because:

- it exists;
- it works;
- it is truthful.

It must demonstrably pass through the runtime pathway being claimed.

---

# 4. Runtime Alignment Categories

Every demonstration pathway shall be classified as one of:

```text
ALIGNED

PARTIALLY-ALIGNED

MISALIGNED

UNKNOWN
```

Definitions:

### ALIGNED

Demonstration path and runtime path are the same.

---

### PARTIALLY-ALIGNED

Core execution path is shared but supporting behaviour differs.

---

### MISALIGNED

The demonstrated path is not the path actually executed.

---

### UNKNOWN

Insufficient evidence exists.

Unknown is preferred to inference.

---

# 5. Initial Scope

The tranche shall assess runtime alignment across:

```text
Governance & Provenance

Telemetry

Fabric

Performance

Developer Tooling

Operator Surfaces

Demonstration Workflows

Narrative Claims

Execution Workflows
```

Priority shall be given to demonstrated capabilities rather than
unused capabilities.

---

# 6. Explicit Non-Scope

AL:3 shall not:

- create new capability;
- recover archived estates;
- introduce simulation;
- revisit completed AL:1 or AL:2 dispositions;
- reopen closed AL:4 recoveries.

If new capability is deemed necessary, authority shall decide whether
that work belongs to a future tranche.

---

# 7. Runtime Alignment Questions

The tranche shall answer:

### RA-1

Does the demonstrated execution path equal the actual execution path?

---

### RA-2

Does every surfaced metric correspond to runtime evidence?

---

### RA-3

Does every demonstrated workflow produce traceable artefacts?

---

### RA-4

Does every demonstration route use the authoritative implementation?

---

### RA-5

Do any alternate execution paths survive which would produce a materially
different result?

---

### RA-6

Is any demonstrated capability bypassing governance,
authorisation, provenance or runtime controls?

---

# 8. Existing Findings Carried Forward

The following are accepted as resolved and shall not be reopened
unless runtime evidence contradicts them:

```text
WS-1
WS-3
P6
P7
DPI-WP-1
AL4 Telemetry
AL4 Fabric
AL4 Performance
```

The tranche consumes their outputs as established baselines.

---

# 9. Future Concerns

The following remain excluded from AL:3 execution:

```text
DX-FC-CHAOS-01

DX-FC-STRESS-01
```

These are future concerns, not runtime-alignment obligations.

No AL:3 work package shall reopen them without explicit authority.

---

# 10. First Work Item

## AL3-WP-1
Runtime Path Inventory

Purpose:

Create a complete mapping between:

```text
Demonstrated Capability

        ↓

Surface

        ↓

API

        ↓

Runtime Component

        ↓

Evidence Source
```

The inventory shall become the authoritative runtime-alignment map
for all subsequent AL:3 work.

---

## Deliverables

```text
AL3-WP1-CAPABILITY-INVENTORY.md

AL3-WP1-RUNTIME-MAP.md

AL3-WP1-RISK-REGISTER.md

AL3-WP1-AUTHORITY-QUESTIONS.md
```

---

## Acceptance Criteria

### AL3-WP1-AC-1

Every demonstrated capability is inventoried.

### AL3-WP1-AC-2

Every capability is mapped to a runtime path.

### AL3-WP1-AC-3

Every capability has an identified evidence source.

### AL3-WP1-AC-4

Potential runtime mismatches are recorded.

### AL3-WP1-AC-5

No implementation changes are performed.

---

# 11. FM-M7 Direction

The Authority directs the executor to favour:

```text
Discovery

Evidence

Classification

Disposition
```

before implementation.

The tranche's first objective is understanding alignment.

Not correcting alignment.

---

# 12. Tranche Success Condition

DEMO-AL:3 succeeds when authority can confidently answer:

> The system demonstrated to users, operators and reviewers is the same
> system that actually executes, records evidence and produces results.

without material runtime ambiguity.

---

# 13. Programme State

```text
DEMO-AL:1 CLOSED

DEMO-AL:2 CLOSED

DPI-WP-1 CLOSED

DEMO-AL:4 CLOSED

DEMO-AL:3 OPEN

DEMO-AL:5 NOT OPENED

DX-FC-CHAOS-01 FILED
DX-FC-STRESS-01 FILED

CAND-0146 PROMOTION DEFERRED
```

---

**DETERMINATION:** APPROVED

**TRANCHE:** OPEN

**FIRST WORK PACKAGE:** AL3-WP-1

**NEXT AUTHORITY EVENT:**
AL3-WP1 Completion Bundle

---
END OF DETERMINATION

---


# ADDENDUM
## AD-DEMO-AL3-OPEN-01-A1
### Runtime Path Checklist Expansion

**Applies To:**
- AL3-WP1-CAPABILITY-INVENTORY.md
- AL3-WP1-RUNTIME-MAP.md

---

# Runtime Alignment Checklist

For every demonstrated capability, complete the following checklist.

---

## RA-C1 — Demonstration Surface

Identify:

```text
Where does the demonstration begin?
```

Examples:

- SPA page
- CLI command
- API invocation
- Operator workflow
- Developer workflow
- Automation workflow

Status:

```text
KNOWN / UNKNOWN
```

---

## RA-C2 — Entry Path

Identify:

```text
What is the actual execution entrypoint?
```

Examples:

```text
CLI
REST
WebSocket
Background execution
Direct module execution
```

Status:

```text
ALIGNED
PARTIAL
MISALIGNED
UNKNOWN
```

---

## RA-C3 — Runtime Path

Document:

```text
Surface
  ↓
API
  ↓
Route
  ↓
Runtime
  ↓
Execution Engine
```

Every hop must be named.

---

## RA-C4 — Authority Path

Document:

```text
Surface
  ↓
Permission Check
  ↓
Authoritative Runtime
```

Verify:

- ROUTE_PERMISSIONS usage
- WS-3 alignment
- no local authority models
- no bypasses

---

## RA-C5 — Evidence Path

Document:

```text
Execution
  ↓
Evidence
  ↓
Trace
  ↓
Artifact
```

Every demonstrated workflow must terminate in evidence.

---

## RA-C6 — Provenance Path

Document:

```text
Capability
  ↓
Runtime
  ↓
Evidence
  ↓
DPI Surface
```

Confirm visibility through governance/provenance surfaces.

---

## RA-C7 — Truthfulness Assessment

The capability shall be classified:

```text
PROVEN
SHOW
EXPLAIN
DEFER
REMOVE
```

and

```text
ALIGNED
PARTIAL
MISALIGNED
UNKNOWN
```

independently.

---

## RA-C8 — Alternate Path Assessment

Answer:

```text
Can the same capability be reached through
a materially different execution path?
```

If yes:

- record path;
- assess divergence;
- record risk.

---

## RA-C9 — Legacy Surface Assessment

Answer:

```text
Does a retired, archived or duplicate route
still exist?
```

If yes:

- destination;
- status;
- ownership.

---

## RA-C10 — Final Runtime Verdict

One of:

```text
RUNTIME-ALIGNED

RUNTIME-PARTIAL

RUNTIME-MISALIGNED

RUNTIME-UNKNOWN
```

---

# Output Requirement

Every capability listed in:

```text
AL3-WP1-CAPABILITY-INVENTORY.md
```

must possess a completed Runtime Alignment Checklist.

---
END OF ADDENDUM

---


# ADDENDUM
## AD-DEMO-AL3-OPEN-01-A2
### Runtime Alignment Risk Register Structure

**Applies To:**
- AL3-WP1-RISK-REGISTER.md

---

# Risk Categories

All risks shall be classified into one or more categories.

---

## RTA-1

Runtime Misalignment

The demonstrated path differs from the executed path.

---

## RTA-2

Authority Misalignment

Execution bypasses WS-3 authority controls.

---

## RTA-3

Evidence Misalignment

Claims exist without runtime evidence.

---

## RTA-4

Provenance Misalignment

Evidence exists but cannot be traced.

---

## RTA-5

Narrative Misalignment

Narrative exceeds runtime reality.

---

## RTA-6

Alternative Execution Path

A second execution pathway exists.

---

## RTA-7

Legacy Surface Leakage

Retired or archived execution surfaces remain reachable.

---

## RTA-8

Demonstration Drift

Demonstrated workflow differs from operational workflow.

---

## RTA-9

Runtime Unknown

Insufficient evidence exists.

---

# Risk Record Structure

Every record shall contain:

```text
ID

Capability

Risk Category

Description

Evidence

Runtime Path

Severity

Likelihood

Disposition

Owner

Destination
```

---

# Severity Scale

```text
CRITICAL

HIGH

MEDIUM

LOW

INFORMATIONAL
```

---

# Disposition Scale

```text
CORRECT

DEFER

ARCHIVE

REMOVE

ACCEPT
```

---

# Runtime Alignment Heatmap

The register shall conclude with:

```text
Aligned Count

Partial Count

Misaligned Count

Unknown Count
```

and

```text
Critical Risks

High Risks

Total Risks
```

to support tranche-level readiness.

---
END OF ADDENDUM

---


# ADDENDUM
## AD-DEMO-AL3-OPEN-01-A3
### CLI Estate Correlation Requirement

**Applies To:**
- AL3-WP1-CAPABILITY-INVENTORY.md
- AL3-WP1-RUNTIME-MAP.md

---

# Authority Finding

The CLI estate is a first-class demonstration surface.

Runtime Alignment cannot be considered complete until every
demonstrated CLI workflow has been evaluated.

---

# Scope

The assessment shall include:

```text
Chord CLI

Sutarti CLI

Operator tooling

Developer tooling

Demonstration helper commands

Bootstrap commands

Visualisation commands
```

and any other command surfaced in:

- documentation;
- demonstrations;
- playbooks;
- runbooks;
- operator guides.

---

# CLI Correlation Matrix

For every command:

```text
Command
```

record:

```text
Command Name

Purpose

Demonstrated?

Y/N

Runtime Entry Point

Primary Runtime Component

Authority Model

Evidence Output

Trace Output

Alignment Status
```

---

# Mandatory Review Candidates

Special attention shall be given to:

```text
chord run

chord visualise

cluster commands

telemetry commands

provenance commands

fabric commands

performance commands
```

because these form part of the demonstrated platform story.

---

# CLI-Specific Questions

## CLI-1

Does the command execute the path it claims?

---

## CLI-2

Does the command invoke the same runtime
used by the platform?

---

## CLI-3

Does the command produce evidence?

---

## CLI-4

Can the command be correlated to:

```text
Runtime
  ↓
Evidence
  ↓
Provenance
```

---

## CLI-5

Does a richer demonstration path exist than
the command actually executes?

---

## CLI-6

Does the command rely upon archived concepts,
simulations or disconnected runtime paths?

---

# Completion Criterion

AL3-WP-1 shall not be considered complete until:

```text
Every demonstrated CLI command

AND

Every demonstrated UI workflow
```

has been correlated against the runtime estate and assigned an
alignment disposition.

---

# Strategic Intent

The goal is to prove:

```text
What the user runs

=
What the system executes

=
What the evidence records
```

for every primary demonstration path.

---
END OF ADDENDUM
