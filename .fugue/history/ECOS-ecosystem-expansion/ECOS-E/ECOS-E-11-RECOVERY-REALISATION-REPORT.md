# ECOS-E:11 — Recovery Realisation Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

Deliverable for commission area **E11-4 (Recovery Path Realisation)**: implement Save, Restore and Recover flows such that recovery restores identity, memory content, replay inputs and lifecycle state where applicable — with Provider Memory as the sole authoritative recovery source (ADR-0113, Principle 4).

## Recovery authority model

Recovery is **boundary-owned**: records re-enter execution only through `MemoryBoundary.restore()` (`chorais/memory/boundary.py:874-897`) or `MemoryBoundary.recover()` (`boundary.py:899-976`). Nothing is reconstructed from execution-private state — the provider record is the sole input, satisfying the ADR-0113 Principle 4 requirements:

- **Attribution** — every recovered record carries a `RECOVERED` transition event with initiator and provider record id; recovery facts carry `attribution.source = "provider-memory"` and the boundary version (`boundary.py:958-966`).
- **Governance validation** — carriage validation (execution-unique identity mandatory) and lifecycle integrity validation per record (`boundary.py:912-916`).
- **Valid record set** — records failing validation are **reported, not dropped**: `recover()` returns them in `facts["rejected_records"]` with reasons (loud failure, `boundary.py:942-946`).

## The three flows

| Flow | Entry point | Behaviour |
|---|---|---|
| Save | `promote()` → `persist()` | Execution payload absorbed, identity stamped, state → `PERSISTENT`, provider mechanics via write pipeline |
| Restore | `restore()` | Single record: inbound translation, carriage validation, `RESTORED` transition + `chorais.restored_at` stamp |
| Recover | `recover()` | Record set: per-record validation, `RECOVERED` transitions, recovery facts summary (counts, rejections, attribution) |

## What recovery restores

Verified against the principal sequence (`tests/memory/test_memory_boundary_replay_survivability.py:62-142`, phases 3–4):

- **Identity** — execution-unique (`exec-A-0001`) and replay-deterministic (`corr-e11-principal`) identity restored intact from persisted state (`:103-108`).
- **Memory content** — text, source, embedding restored via `CanonicalMemoryRecord.from_entry()`.
- **Replay inputs** — replay sequence ordinals and correlation identity survive, enabling `capture_replay_inputs()` on recovered records.
- **Lifecycle state** — persisted `persistent` state restored; transition history (`promoted` → `recovered`) rebuilt from stored events (`:105-108`).

## Loud failure on corruption

- Carriage-less entries raise `MemoryCarriageError` in `restore()`; in `recover()` they are rejected with reasons in facts (`tests/memory/test_memory_boundary_lifecycle.py:100`).
- Unrecognised lifecycle states raise `MemoryLifecycleError` rather than being silently defaulted (`tests/memory/test_memory_boundary_identity_carriage.py:149`).

## Evidence

- **E-S** `chorais/memory/boundary.py:874-976` (restore/recover), `boundary.py:487-540` (inbound validation).
- **E-T** `tests/memory/test_memory_boundary_lifecycle.py:83` (recovered transition), `:100` (loud rejection of carriage-less records), `:71` (lifecycle state persists through provider).
- **E-R** Principal sequence phase 3: fresh `FilePersistentMemoryProvider` instance recovers the complete Execution A record set from disk after simulated process termination.
