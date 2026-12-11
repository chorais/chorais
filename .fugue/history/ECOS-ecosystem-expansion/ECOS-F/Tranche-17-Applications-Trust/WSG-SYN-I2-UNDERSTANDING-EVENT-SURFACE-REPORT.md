# SYN-I2 — Understanding Event Surface Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I2) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Reports the realised Understanding Event surface (SYN-X4, AC-SYN-3): the RS-12 event as a first-class runtime concept, its identity derivation, its carriages, its disclosed absences, and the consistency requirement with ACA-09 D-2.

## 2. Event identity — derived, deterministic (Fact)

The Understanding Event identity is **derived, never assigned**: `EventIdentity(goal, strategy, working set, result)` = `"fa-understanding-event-syn-"` + the first 32 hex characters of SHA-256 over the four lineage digests. No timestamp, no execution salt, no wall clock enters the identity. Consequences (all observed):

- Two formations over identical declared inputs derive **identical event identities** (Fixture A equivalence; battery records 01 vs 20 vs 10).
- The identity is *carved out of* the lineage it witnesses: it cannot be computed without the goal, strategy, working-set and result digests, so a carried identity that disagrees with the recomputed identity is a detectable tamper (replay pin discipline).
- The battery identities of record: unconditioned `fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea`; conditioned `fa-understanding-event-syn-c273c6b622d47f38eceb2e3f39d0be98`; MPV `fa-understanding-event-syn-d131215d2fead6d839d57c5f658321d4`.

**Inference:** this satisfies ADDENDUM-01 §2's core question in the event dimension — the event is a **reconstructable understanding state reference**, not a snapshot label or a cache key: it is a pure function of the understanding lineage.

## 3. Event carriages (Fact)

Every `lattice synthesis run` output renders the constructed event and its carriages (observed verbatim in `/tmp/syn-evidence/01-run-unconditioned.txt`):

| Carriage | Rendering | Posture |
|---|---|---|
| Driving perspective | `driving perspective: FA-PERSPECTIVE/fa-perspective-001` | carried as declared; explicit-None posture disclosed when nil (ADR-0123 D-6) |
| Lens chain | `lens chain: empty (disclosed empty-chain posture — no lens was declared)` or per-entry `lens` / `position` / `flow-type` / `version` fields | the declared chain, consumed verbatim (lowercase-hyphenated carriage keys of the event construct of record) |
| Input knowledge | one `input knowledge: CLASS/ID` line per declared corpus reference | the declared corpus, verbatim — never re-derived or widened |
| Signal carriage | `signal carriage: empty (disclosed absence — no stimulus source exists at this surface; signals are never fabricated)` | disclosed absence at this surface (SYN-I1 §8) |
| Attribution | `attribution: lineage attribution requested-by/executed-by lattice-synthesis; reviewed-by/approved-by NOT carried — the Synthesis Service does not review or approve (disclosed absence; TD-SYN-4)` | DP-ID-E attribution roles; never fabricated |
| Provenance | Stewardship Service / Service Realisation / Realised Chain lines | service identity pinned into the event record |
| Completion | `completion: not completed (constructed, never completed — the completion boundary M-B4-4 is reached only through the runtime Complete surface)` | integration posture preserved |

## 4. Consistency with ACA-09 D-2 (Fact; source of record)

The event construct is the runtime `internal/understandingevent` construct of record — unchanged. The RS-12 stage constructs the event **through the accepted runtime path** (_lens entry carriage keys, disclosed-absence disciplines and the lens-chain shape are the runtime's own, exercised not re-modelled_). The Synthesis Service adds no event field, no event class and no event semantics — it surfaces, stewards and hands off the event as realised (commission §1: no new understanding engine; ADDENDUM-02 Purpose: prefer existing structures). **Fact:** register revision 18 unchanged; no new contract class.

## 5. Event → candidate carriage continuity (Fact)

The RS-14 Engram Candidate consumes the event verbatim (EI-1): perspective lineage (driving perspective + contributors), lens lineage, signal lineage, understanding confidence (absent remains absent, DP-UE-D), provider provenance (provenance, never authority — DG-08 DP-ID-C, RAT-RS14-F6) and the event identity itself. The battery outputs demonstrate the continuity end-to-end: the event identity printed at the RS-12 surface is the same identity pinned in the governance handoff (`handoff pins: engram candidate …; understanding event fa-understanding-event-syn-… (RS-15 carries, never decides)`).

## 6. Signals (Fact)

Understanding Signals are a ratified Synthesis responsibility (WSG-SYN ratification §5: "Understanding Signals" owned by Synthesis). At this surface the signal carriage is a **disclosed absence**: no stimulus source exists at the CLI execution surface, and signals are never fabricated. The ownership is realised as stewardship (the event carries the signal lineage slot; the posture is disclosed), not as signal generation. **Inference:** signal generation is a future-surface concern requiring its own definition act; the realised posture neither claims nor forecloses it.

## 7. Determination

The Understanding Event is a first-class runtime concept on the Synthesis surface: derived deterministically, carried verbatim from the accepted runtime construct, disclosed where absent, and continuous from formation through governance handoff. AC-SYN-3 is satisfied; SYN-X4 is realised.
