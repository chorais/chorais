# ECOS-E:14 — Replay Survivability Reassessment Report

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E14-5 Replay Survivability Reassessment. `Replay-Survivable` is reassessed
across providers using the implemented Memory Core (E:11), governance
surfaces (E:12) and capability-aware runtime (E:13), with the E:10 outcome
classes: **Unmet / Partially Met / Satisfied / Conditionally Satisfied**.

Governing discipline (unchanged, verified holding): Replay-Survivable is a
**derived** property (ADR-0114 Determination 6) — identity carriage +
boundary selection + provider durability. It is never provider-advertised;
the machine-verified sweep confirms no provider declares it.

## Per-provider reassessment

| Provider | `continuity_class` | E:14 reassessment | Basis |
|---|---|---|---|
| FilePersistentMemoryProvider | `restart-survivable` (+ prose durability conditions) | **Conditionally Satisfied** — satisfied within its declared continuity conditions (state survives process termination and recreation within the same storage root; no deployment durability claimed) | Full sequence re-executed under the capability-aware runtime (below) |
| FaissVectorMemoryBackend | `execution-only` (declared E:14) | **Unmet** — honestly declared as such; continuity ends with the process | Declared Class C fact states the ephemeral reality |
| InMemoryMemoryBackend | — (undeclared) | **Unmet** — ephemeral by construction; no continuity declaration | Census |
| SQLiteMemoryBackend | — (undeclared) | **Potentially Satisfiable, undeclared** — file-backed storage suggests a continuity class could honestly be declared, but the fact is provider-authoritative and E:14 does not invent it; no replay evidence exists for this provider | Routed (INV-E14-8) |
| RedisMemoryBackend | — (undeclared) | **Condition-Dependent, environment-routed** — persistence is `"configurable"` (Unverified); assessment requires deployment evidence and environment configuration outside offline scope | Routed |
| QdrantMemoryBackend | — (undeclared) | **Condition-Dependent, environment-routed** — persistence is `"durable"` (Unverified); same routing | Routed |

## E:11 principal sequence re-executed (E-T)

`tests/memory/test_trust_audit_alignment.py::TestReplaySurvivabilityReassessment`
re-executes the E:11 sequence **under the E:13 capability-aware runtime**:

```
persist (×2, replay_sequence, RESTART_SURVIVABLE)
→ terminate (all Execution-A objects discarded)
→ recreate (registry + runtime rebuilt from persisted state only)
→ recover (2 recovered, 0 rejected)
→ replay (correlation-scoped, deterministic reconstruction)
→ identity continuity verified (correlation, execution-id match)
```

All assertions pass using only persisted state via the dedicated
file-based persistent test provider — the human-inspectable store remains
the reference implementation for replay and survivability validation.

## E:10 → E:14 posture change

| E:10 factor | Position | E:14 position |
|---|---|---|
| Identity Carriage | Absent | **Implemented** (E:11); re-verified |
| Replay Inputs | Absent | **Implemented** (E:11); re-verified |
| Recovery Evidence | None | **Demonstrated** (E:11); re-verified |
| Replay Evidence | None | **Demonstrated** (E:11/E:13); re-verified under capability-aware selection |
| Replay-Survivable conclusion | UNMET ×5 | **Not unconditionally unmet**: demonstrable and evaluatable where continuity conditions permit (FilePersistent: Conditionally Satisfied); honestly Unmet for execution-only/ephemeral providers; condition-dependent for environment-routed providers |

## Determinations

1. The E:10 blanket "Replay-Survivable: UNMET" conclusion is superseded by
   a per-provider posture: conditionally satisfiable where continuity
   conditions are declared and demonstrated; unmet where the provider
   honestly declares execution-only/ephemeral continuity; condition-
   dependent where assessment requires deployment evidence.
2. No maturity or trust state is assigned by this report — elevation of
   any provider's replay posture through the E:10 maturity ladder remains
   a framework/GOV evaluation.
3. ADR-0110, ADR-0111 and ADR-0113 are preserved: replay remains
   deterministic reconstruction (not private-state resume), identity
   carriage remains boundary-owned, lifecycle state persists through the
   canonical record.
