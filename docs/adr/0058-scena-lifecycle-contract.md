# ADR-0058: Scena Lifecycle Contract

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)
Status: Accepted
References: X.8 scena creation and ingestion spec, retention policy ADR-0059

This ADR defines the scena lifecycle contract and does not restate the operational details already delegated by downstream specs.

## Context

A scena is a fully replayable, immutable execution artifact. Lifecycle state, storage tier, replay promotion, and retention handling must remain governed by this ADR without duplication elsewhere.

## Decision

- Scenas are keyed by `run_id`.
- Scenas are immutable after creation.
- Lifecycle states are `PENDING`, `ACTIVE`, `FAILED`, `GREEN_END`, `ARCHIVED`, and `PURGED`.
- Storage tiers are `HOT`, `WARM`, and `COLD`.
- Replay promotion creates a new scena instead of mutating the original.
- Retention is policy-driven and workspace-visible.

## Registry Expectations

- `RegistryEntry` is authoritative for HOT-tier scenas.
- `ScenaRegistry` exposes `get_scena`, `archive_scena`, `purge_scena`, and `promote_scena`.
- Replay sealing and diagnostics consume this lifecycle contract.

## Determinism and Replay Safety

The lifecycle contract remains deterministic and replay-safe. It is not duplicated in ingestion or diagram documents.
