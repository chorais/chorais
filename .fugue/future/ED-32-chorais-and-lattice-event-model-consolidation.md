# ED-32 — Chorais And Lattice Event Model Consolidation

## Registered Future Concern

---

# Document Metadata

| Field | Value |
|---------|---------|
| Concern ID | ED-32 |
| Concern Name | Chorais And Lattice Event Model Consolidation |
| Status | FUTURE CONCERN — Unresolved, Not Scheduled |
| Programme Classification | Cross-Part Architecture Concern |
| Origin | Authority Directive — Register ED-32 (ECOS-F Architecture Authority, 2026-11-18), issued following IA-06 Stimulus Surface Contract implementation-architecture work and observation of the independent Chorais execution/event model |
| Registered By | ECOS-F Architecture Authority — directed registration, 2026-11-18 |
| Content Provenance | **Concern document below is Authority-verbatim** (issued with the registration directive). The metadata table and cross-reference note are executor recording apparatus |
| Source Artefacts | `IA-06 Stimulus Surface Contract` (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/implementation-architecture/IA-06-stimulus-surface-contract.md`); Chorais execution model surfaces (`.fugue/codebase-guide.md` — scena → IR → EffectiveIR → runtime pipeline, Scena execution, workflow orchestration, runtime behaviour); ED-31 (Stimulus Surface, Reinforcement And Memory Telemetry) |
| Placement Note | Held alongside the ED register (`future-concern-register.md`) as a programme-level concern document, following the ED-29/ED-30/ED-31 placement precedent. It is not an ED evidence-disposition record in the source-finding lineage sense and does not fully adopt that register's record contract; the register entry records it under the next available ED number (ED-32) per the Authority's direction |
| Cross-References | **ED-31** — `.fugue/future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md` (Stimulus Surface question; **this concern supplements ED-31 and does not supersede it**); **IA-06 §12.2** — Stimulus Surface Contract, Cross-System Considerations: *"Potential future platform-wide event convergence remains explicitly outside the scope of IA-06"*; **ED-29 / ED-30** — RegistryHub evolution precedent, cited by the Authority as an analogy only and explicitly not as proof of convergence. See the Concern Document for the full Research Questions and Important Constraints |
| Record Date | 2026-11-18 |

# Recording Note

No programme or tranche is opened by this record. This is a recorded
concern only: not a programme, not a tranche, not scheduled work, not
an ADR, not an architecture decision, not a governance act, not an
implementation selection, not a technology selection and not a
platform commitment. Per the Authority directive, ED-32 records the
event-model consolidation question only and performs no architectural
decision; no assumption of convergence is made and no changes to
IA-06 or existing Chorais execution models are authorised by this
registration.

---

# Concern Document (Authority-Verbatim)

# ECOS Ecosystem Development

# ED-32

## Chorais And Lattice Event Model Consolidation

### Classification

```text
Future Concern

Unscheduled
```

### Status

```text
FUTURE CONCERN — Unresolved, Not Scheduled
```

### Programme Classification

```text
Cross-Part Architecture Concern
```

---

# Problem Statement

Lattice introduces IA-06 Stimulus Events as an immutable observation
model supporting knowledge usage, understanding telemetry, aggregation
and future evolution policies.

Chorais already possesses execution-oriented event concepts through
Scena execution, workflow orchestration, runtime behaviour and
platform event processing.

The architectural question is whether:

```text
Lattice Stimulus Events
```

and

```text
Chorais Execution Events
```

represent:

```text
Different views of the same architectural concept
```

or

```text
Fundamentally different event families.
```

At present there is insufficient evidence to warrant convergence.

The RegistryHub experience demonstrated that local architectural
patterns may later reveal broader applicability across ECOS-F. Event
architecture may follow a similar trajectory.

---

# Research Questions

1. Are Stimulus Events and Execution Events fundamentally different
   concepts?

2. What overlap exists between Lattice Stimulus categories and
   Chorais runtime events?

3. Could a common ECOS-F Event Contract emerge?

4. What ownership boundaries would be affected?

5. Would convergence simplify or complicate subsystem autonomy?

6. What implications would convergence have for Scena execution?

7. What implications would convergence have for Governance eventing?

8. What implications would convergence have for distributed mesh
   operation?

---

# Important Constraints

- No assumption of convergence.
- No platform event architecture is authorised.
- No changes to IA-06.
- No changes to existing Chorais execution models.
- RegistryHub evolution must not be used as proof that convergence is
  correct.

---

# Recommended Trigger

Review after implementation experience exists for:

```text
IA-06 Stimulus Surface
```

and

```text
the currently planned Chorais execution/event system.
```

---

# Desired Outcome

A future evidence-based determination regarding whether ECOS-F
benefits from:

```text
Independent event systems
```

or

```text
A shared event architecture.
```

---

This document records the concern only and performs no architectural
decision.
