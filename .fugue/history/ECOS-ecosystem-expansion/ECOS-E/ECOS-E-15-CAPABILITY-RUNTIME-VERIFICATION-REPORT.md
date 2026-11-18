# ECOS-E:15 Capability Runtime Verification Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

The E:13 capability-runtime conclusions remain valid under re-execution.
The full chain — Capability Declaration → Projection → Negotiation →
Selection → Provider Resolution → Condition Evaluation → Capability
Consumption → Runtime Behaviour — passes through the automated corpus,
including a real end-to-end CLI provider invocation after this tranche's
golden repair.

## Verification matrix (RT-1 … RT-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| RT-1 | Negotiation verified | Discover/Match/Resolve/Fallback/Reject lifecycle passes; declared fallbacks only | 4 | Capability negotiation suites in `tests/unit -k memory` (699 passed) |
| RT-2 | Selection verified | Name-primary / kind-refined / capability-verified selection passes; snapshot-based and auditable | 4 | Capability selection suites |
| RT-3 | Resolution verified | Provider identity, kind, capability and condition requirements honoured; loud unavailability gate proven | 5 | ECOS-D:5 real-wired suite (10 passed); CLI-mode-B goldens |
| RT-4 | Consumption verified | Capability-gated consumption (write, embedding, retrieval, filtering, delete, vector search) with loud absence handling | 4 | Capability consumption suites; INV-9-10 / INV-9-12 closures hold |
| RT-5 | Runtime assessment produced | This report | 4 | — |

## Real-wired confirmation

The repaired CLI Mode B goldens execute the real delegated provider
pipeline: transport construction with both loud-resolution gates, provider
registry resolution through the hub, X.9 gate, deterministic backend
invocation, and response interpretation into the delegation response
envelope. This confirms the capability runtime is not merely unit-green
but operationally reachable through the certified CLI surface.

## Verdict

E:13 conclusions — capability-aware, loud, deterministic runtime behaviour
— are **confirmed** under programme verification.
