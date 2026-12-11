# SYN-EC1 — Engram Candidate Sufficiency Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · ADDENDUM-01 §7 / ADDENDUM-02 · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** (field list from `internal/generation/engram.go` `EngramCandidate`, the runtime structure of record — the existing model was reviewed, no new schema proposed) / **Inference** (classifications).

## 1. Method

Every field of the existing `EngramCandidate` structure of record (RS-14, ECOS-F:15 WS-D ADDENDUM-09) is classified against four purposes — **Replay**, **Reconstruction**, **Governance**, **Lineage** — as **Essential** (the purpose fails without it), **Useful** (sharpens or cross-checks), or **Decorative** (carried posture; disclosed absences ride the same fields). Per ADDENDUM-02: existing structures were preferred; the classification below is the review of record.

## 2. Matrix

| Field | Purpose | Replay | Reconstruction | Governance | Lineage | Notes |
|---|---|---|---|---|---|---|
| `UnderstandingEvent` | event identity | **Essential** | **Essential** | Useful | **Essential** | derived deterministic identity; the reconstruction key |
| `PerspectiveLineage.DrivingPerspective` | EI-1 | Essential | Essential | Essential | Essential | explicit-None disclosed when nil (ADR-0123 D-6) — nil is itself reconstructable posture |
| `PerspectiveLineage.Contributors` | EI-1 | Useful | Essential | Useful | Essential | verbatim; empty is a valid disclosed posture |
| `LensLineage` | EI-1 | **Essential** | **Essential** | Useful | Essential | the Fixture D divergence pin (conditioning carriage); empty-chain Serial posture disclosed |
| `SignalLineage` | ADDENDUM-09 §4 | Useful | Useful | Useful | Useful | disclosed absence at this surface; slot preserved |
| `UnderstandingConfidence` | DP-UE-D | Useful | Useful | **Essential** | Useful | absent remains absent; classification, never a value |
| `EvidenceLineage` | EI-1 | Useful | **Essential** | **Essential** | **Essential** | union of consumed candidates' evidence, candidate-then-citation order, never de-duplicated |
| `DerivedAssertionCandidates` | EI-1/EI-5 | **Essential** | **Essential** | **Essential** | **Essential** | carried verbatim; the payload being stewarded |
| `ProviderProvenance` | DG-08 DP-ID-C | Useful | Useful | Essential | Useful | provenance, never authority (RAT-RS14-F6) |
| `CandidateEstateDigest` | EI-5 | **Essential** | **Essential** | Useful | **Essential** | pins the consumed RS-13 estate — validity scope |
| `ResultDigest` / `GoalDigest` / `StrategyDigest` / `WorkingSetDigest` | EI-5/GI-3 | **Essential** | **Essential** | Useful | **Essential** | one lineage throughout; the event identity is derived from these |
| `RequestedBy` / `ExecutedBy` | DP-ID-E | Useful | Useful | **Essential** | **Essential** | attribution; reviewed-by/approved-by never fabricated |
| `KnowledgeState` | DP-ID-E | Useful | Useful | Useful | Useful | disclosed posture of the working set |
| `GovernanceBoundary` | EI-4 | Useful | Useful | **Essential** | Useful | the boundary carried as text — "carries, never decides" |
| `Digest` | UR-F3 | **Essential** | **Essential** | **Essential** | **Essential** | canonical digest; the replay pin and tamper detector |

## 3. Sufficiency verdict (Inference from Facts)

**The existing model is sufficient** for replay, reconstruction, governance review and lineage inspection (formal determination in SYN-EC4). Two observations:

1. The permitted-difference set of ENG-EQ-1 (identifier, timestamp, salt) is **empty by construction** — the model carries no wall-clock or salt fields, which is *why* byte-identical reformation is achievable.
2. No field is classified Decorative for governance: every field either feeds a governance-visible property or carries a disclosed absence. No field names a governance-decision surface (EI-4 carriage discipline).

**Minimum additions required: none.**
