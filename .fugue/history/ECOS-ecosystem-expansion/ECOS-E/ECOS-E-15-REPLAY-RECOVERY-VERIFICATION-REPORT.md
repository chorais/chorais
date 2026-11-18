# ECOS-E:15 Replay & Recovery Verification Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

The E:11 replay-survivability conclusions continue to hold. The
persist → recover → replay → identity-continuity sequence passes:
**`tests/replay_golden`: 5 passed + 25 subtests**, with the memory and
integration suites green alongside. Replay and recovery behaviour is
repeatable through automated evidence.

## Verification matrix (RP-1 … RP-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| RP-1 | Persistence verified | Persistence paths pass against the FilePersistent reference provider and in-process surfaces | 5 | `tests/memory` (158), replay golden corpus |
| RP-2 | Recovery verified | Recovery restores identity, memory content, replay inputs and lifecycle state | 4 | `tests/replay_golden` (5 + 25 subtests) |
| RP-3 | Replay verified | Deterministic-reconstruction replay executes from persisted state | 5 | `tests/replay_golden` |
| RP-4 | Identity continuity verified | Identity echo assertions hold across persist → terminate/recreate → restore → replay | 5 | Replay golden subtests |
| RP-5 | Replay assessment produced | This report | 4 | — |

## Cohesion note

The corpus cohesion review identified **four independent copies** of the
replay-survivability sequence across the corpus. Functionally this is
healthy redundancy — the principal survivability evidence is exercised
from several angles — but the copies carry drift risk if the canonical
sequence evolves. Recorded as an inventory item; consolidation was not
performed in this tranche (verification scope).

## Verdict

Replay-Survivability remains **demonstrable** under the continuity and
durability characteristics of the assessed providers, consistent with the
E:11 and E:14 determinations.
