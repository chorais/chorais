---
name: programme-close
description: Retire a completed programme and preserve it as a complete historical governance record. Verifies closure preconditions (programme determination exists, completion authority recorded, no active tranches, successor state known), freezes and archives programme artefacts into the History Root, retires operational state, and generates the closure checklist, blockers, closure record, and close report. Use when the user says "close the programme", "retire the programme", "archive the programme", or asks to transition a completed programme into historical programme records after its completion authority.
---

# Fugue Skill Specification: programme-close

**Skill Name:** `programme-close`  
**Version:** v0.1 (Draft)  
**Classification:** Programme Governance  
**State Impact:** Mutating  
**Predecessors:** programme-determine, Programme Completion Authority  
**Successor Activities:** Successor Programme Opening, Archive Consumption

---

# Purpose

The purpose of `programme-close` is to retire an active programme and preserve it as a complete historical governance record.

Programme Close:

- verifies closure prerequisites
- freezes programme state
- archives programme artefacts
- preserves tranche topology
- records final programme status
- prepares successor-consumable historical evidence

This skill does not:

- determine completion
- evaluate readiness
- grant authority
- modify programme outcomes

Those activities must already have occurred before Programme Close begins.

---

# Lifecycle Position

```text
programme-open

↓

tranche execution

↓

programme-determine

↓

programme completion authority

↓

programme-close

↓

successor programme
```

---

# Core Principles

## Historical Preservation

Programme closure preserves programme truth.

No historical artefacts are rewritten.

Corrections remain separate records.

---

## Archive, Do Not Reinterpret

Programme Close archives:

```text
What happened
```

not:

```text
What should have happened
```

Interpretation belongs to Programme Determine.

---

## Final State Preservation

Operational artefacts remain valuable historical evidence.

Programme Close promotes operational artefacts into archival artefacts rather than deleting them.

---

# Preconditions

Programme Close must verify the following.

---

## PC-1 Programme Determination Exists

A completed determination record exists.

Examples:

```text
programme determination

programme completion determination

programme review
```

---

## PC-2 Completion Authority Exists

The programme has been explicitly completed by authority.

Programme Close may not act as the completing authority.

---

## PC-3 No Active Tranches

No tranche may remain in:

```text
ACTIVE
```

state.

If active tranche work exists:

```text
STOP
```

---

## PC-4 Successor State Is Known

One of:

```text
Successor Programme

Operational Transfer

Maintenance

Retirement

No Successor
```

must be explicitly recorded.

---

# Closure Checklist

Create:

```text
.fugue/state/programme-close-checklist.md
```

Verify:

## Governance

- [ ] Programme Determine completed
- [ ] Programme Completion Authority recorded
- [ ] No active tranche exists
- [ ] Successor state identified

## Artefacts

- [ ] programme-charter present
- [ ] programme-completion-model present
- [ ] programme-debt-register present
- [ ] programme-map present
- [ ] tranche-map present

## Historical Readiness

- [ ] programme determination archived
- [ ] final tranche closures archived
- [ ] debt disposition state captured
- [ ] successor inputs preserved

## State Retirement

- [ ] operational artefacts identified
- [ ] archive paths confirmed
- [ ] archival structure created

---

# Phase 1 - Load Programme Context

Load:

```text
programme-charter.md

programme-completion-model.md

programme-inputs.md

programme-debt-register.md

programme-map.md

tranche-map.md
```

Load:

```text
Programme Determine output

Programme Completion Authority

Final tranche closure records
```

Establish programme identity and completion status.

---

# Phase 2 - Verify Closure Eligibility

Validate all closure checklist items.

If any mandatory condition is unsatisfied:

```text
STOP
```

Generate:

```text
closure-blockers.md
```

Do not proceed.

---

# Phase 3 - Freeze Programme State

Create a frozen programme archive location:

```text
History Root/<PROGRAMME_ID>/programme-state/
```

Purpose:

Preserve final operational state exactly as it existed at programme closure.

---

# Phase 4 - Archive Artefacts

Archive the following.

## Programme Definition

```text
programme-charter.md

programme-completion-model.md

programme-inputs.md

programme-debt-register.md

programme-map.md
```

Destination:

```text
History Root/<PROGRAMME_ID>/programme-state/
```

---

## Operational State

```text
tranche-map.md

programme-open-report.md

programme-determine outputs

programme close checklist
```

Destination:

```text
History Root/<PROGRAMME_ID>/programme-state/
```

---

## Programme Reviews

```text
determinations

readiness reviews

authority records
```

Destination:

```text
History Root/<PROGRAMME_ID>/programme-history/
```

---

# Archive Mapping

| Source | Archive Destination |
|----------|----------|
| programme-charter.md | programme-state/programme-charter.md |
| programme-completion-model.md | programme-state/programme-completion-model.md |
| programme-inputs.md | programme-state/programme-inputs.md |
| programme-debt-register.md | programme-state/programme-debt-register.md |
| programme-map.md | programme-state/programme-map.md |
| tranche-map.md | programme-state/tranche-map.md |
| programme-open-report.md | programme-state/programme-open-report.md |
| programme-determine output | programme-history/ |
| completion authority records | programme-history/ |
| readiness determinations | programme-history/ |
| closure record | programme-history/ |

---

# Phase 5 - Generate Programme Summary

Create:

```text
History Root/<PROGRAMME_ID>/programme-state/programme-summary.md
```

Contents:

## Identity

Programme name.

Programme duration.

Programme status.

---

## Purpose

Original programme purpose.

---

## Final Determination

Example:

```text
COMPLETE

COMPLETE_WITH_ROUTED_DEBT

COMPLETE_WITH_UNRESOLVED_DEBT

NOT_COMPLETE
```

---

## Notable Outcomes

Key outcomes achieved.

---

## Successor

Successor programme or disposition.

---

## Archive Contents

Reference archived artefacts.

---

# Phase 6 - Generate Closure Record

Create:

```text
History Root/<PROGRAMME_ID>/programme-history/programme-closure-record.md
```

Contents:

## Programme

Identity.

---

## Closure Date

Programme closure date.

---

## Determination Result

Reference determination outcome.

---

## Completion Authority

Reference authority source.

---

## Successor State

Recorded successor disposition.

---

## Debt State

Final debt classifications:

```text
Resolved

Routed

Deferred

Abandoned

Unknown
```

---

## Archive Verification

Archived artefacts.

Verification status.

---

# Phase 7 - Retire Active State

Retire programme operational state.

Active state should no longer present the programme as current.

Examples:

```text
OPEN

ACTIVE

CURRENT
```

may no longer appear.

Preserve historical copies.

Never delete archived artefacts.

---

# Phase 8 - Generate Close Report

Create:

```text
.fugue/state/programme-close-report.md
```

Contents:

- closure eligibility checks
- archived artefacts
- verification results
- archive locations
- successor information
- confidence assessment

---

# Phase 9 - Present Briefing

Provide a concise briefing.

Include:

- programme
- determination result
- successor state
- archive location
- archived artefacts
- any remaining routed debt

Refer users to closure artefacts for detail.

---

# Outputs

## Working State

```text
.fugue/state/programme-close-checklist.md

.fugue/state/programme-close-report.md
```

---

## Historical Record

```text
History Root/<PROGRAMME_ID>/

programme-state/
programme-history/
```

---

# Explicit Non-Goals

This skill never:

- determine programme completion
- grant programme completion authority
- perform readiness evaluation
- create successor programmes
- modify archived historical records
- alter determination outcomes

---

# Success Criteria

Programme Close succeeds when:

- all programme artefacts have been archived
- programme operational state has been retired
- tranche topology has been preserved
- programme history is consumable without active-state artefacts
- successor programmes can discover all required information from History Root

---

# Provenance

Derived from:

- HITL-3 Programme Completion Determination
- History Root Canonicalisation
- Programme Governance Layer Design

The skill formalises the transition from active programme state to historical programme record and serves as the final archival stage in the programme governance lifecycle.
