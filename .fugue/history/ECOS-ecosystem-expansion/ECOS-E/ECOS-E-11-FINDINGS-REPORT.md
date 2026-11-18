# ECOS-E:11 — Implementation Findings Report

**Work Unit:** ECOS-E:11 (Memory Core Realisation — Boundary + Identity + Replay)
**Classification:** Implementation
**Authority:** figurativelycthulhu
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

ECOS-E:11 realised the foundations of the ratified Memory Governance Stack as runtime capability: the Memory Boundary (`chorais/memory/boundary.py`, 1444 lines), the Canonical Memory Record, end-to-end identity carriage (ADR-0111), boundary-owned persistence orchestration, recovery and replay paths (ADR-0113), and a dedicated test-only persistent provider. The principal commission sequence — persist → process termination → recreate → restore → replay → identity-continuity verification, using only persisted state — is demonstrated in test. The ECOS-E:10 conclusion "Replay-Survivable: UNMET" is now materially re-evaluatable by authority.

No GOV implementation was performed; governance-facing metadata are facts, not verdicts.

## What was built

| Artefact | Path | Role |
|---|---|---|
| Memory Boundary | `chorais/memory/boundary.py` | ADR-0110 surface: promotion, persistence orchestration, restoration, translation, carriage, replay, lifecycle semantics, attribution |
| Canonical Memory Record | `CanonicalMemoryRecord` (boundary.py:356) | E11-2 canonical shape with identity/lifecycle/replay/boundary/persistence field groups |
| Dual identity | `ExecutionIdentity` (boundary.py:274) | ADR-0111 carriage: execution-unique + replay-deterministic identity |
| Replay machinery | `ReplayPlan` / `select_for_replay` / `validate_replay` | ADR-0113 P3 deterministic reconstruction by selection |
| Lifecycle machinery | `MemoryLifecycleState` / transitions / `record_deletion` | ADR-0113 states, transition events, deletion-fact provenance |
| Facts surfaces | `PersistenceFacts`, `DeletionFact`, `governance_facts()`, `assess_replay_survivability()` | Governance-facing metadata — facts, not verdicts |
| Test provider | `tests/memory/file_persistent_memory_provider.py` | Commission-required test-only, deterministic, human-inspectable, file-backed provider |
| Test suite | `tests/memory/test_memory_boundary_*.py` | 23 tests across carriage, lifecycle, replay-survivability |

## Findings of record

**F-E11-1 — The boundary is realisable without touching either family.** The entire ADR-0110 surface was implemented as one module importing only memory-family public surfaces; the provider protocol (`chorais/memory/backend.py`) and existing backends are unmodified. Dependency direction runtime → memory holds; the boundary reads runtime context structurally, never by import.

**F-E11-2 — Identity carriage is structurally enforceable.** Reserved `chorais.*` metadata namespacing plus construction-time guards (mandatory `execution_id`; spoof-resistant promotion; DELETED-only-with-provenance) convert ADR-0111/ADR-0113 obligations into structural invariants rather than conventions. Carriage failure is loud everywhere it can occur.

**F-E11-3 — Replay-survivability is a composition of three now-present inputs.** Carriage (present), boundary selection (available), provider durability (declared + demonstrated for the test provider). The derived property is assessable; provider gating remains for production substrates.

**F-E11-4 — The capability floor of the test provider is honest.** All Class A/B declarations (`supports_write`, `supports_filters`, `supports_json_crud`, `supports_embedding`) are exercised by the suite; `supports_vector_search: False` and scoped `continuity_class: "restart-survivable"` are declared with explicit durability conditions and no L4/L5 implication (trust-audit discipline held).

**F-E11-5 — F-8A-1 routing surface now exists.** The boundary is in place as the promotion/translation/carriage surface through which the E:8E roadmap Phase 1 repair will route. E:11 did not repair the F-8A-1 defect family (out of commission scope); the defect remains recorded and routed.

**F-E11-6 — `MemoryEntry` metadata immutability shaped the design.** `MappingProxyType` wrapping forced all lifecycle progression to be copy-and-restamp rather than in-place mutation (`_restamp`, boundary.py:1250-1271) — consistent with the frozen-record model and incidentally eliminating a class of aliasing bugs.

**F-E11-7 — Governance-fact vocabulary was guarded by test.** The governance facts surface is asserted (in test) to contain no trust/verification/maturity/compliance vocabulary, mechanically protecting the "facts, not verdicts" commission constraint (`test_memory_boundary_replay_survivability.py:199-204`).

## ADR compliance

- **ADR-0107/0108/0109** — layer separation, execution privacy, provider context-freedom preserved and verified in test (no context object crosses the membrane; provider store asserted context-free).
- **ADR-0110** — all seven verified responsibilities now realised in code (see Boundary Ownership Verification Report).
- **ADR-0111** — dual identity implemented; structural adaptation without family coupling.
- **ADR-0112** — persona/scena scoping labels carried as declared visibility metadata.
- **ADR-0113** — canonical states only; hibernation excluded from canonical records; transitions recorded as events; revocation ≠ deletion ≠ expiration; deletion-fact provenance structural; retention hint carried as owner-declared metadata.
- **ADR-0114** — capability absence expressible (`supports_vector_search: False`); loud failure; replay-survivability derived, never provider-advertised; capability declarations evidence-scoped.

No ADR amendment, clarification or supersession is recommended by this tranche.

## Acceptance matrix

### Identity (ID-1…ID-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| ID-1 | Identity carriage implemented | ✅ | `ExecutionIdentity` + reserved namespace, `boundary.py:274-353, 710-797` |
| ID-2 | Identity preserved on write | ✅ | `tests/memory/test_memory_boundary_identity_carriage.py:39` |
| ID-3 | Identity preserved on persistence | ✅ | `:60` (round-trip through provider store + fresh instance) |
| ID-4 | Identity preserved on recovery | ✅ | principal sequence phase 3, `test_memory_boundary_replay_survivability.py:103-108` |
| ID-5 | Identity preserved on replay | ✅ | principal sequence phase 4, `:120-142` |

### Persistence (PS-1…PS-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| PS-1 | Persistence implemented | ✅ | `MemoryBoundary.persist`, `boundary.py:799-872` |
| PS-2 | Persistence ownership verified | ✅ | semantics/mechanics split demonstrated, `test_memory_boundary_replay_survivability.py:145-174` |
| PS-3 | Recovery implemented | ✅ | `restore()` / `recover()`, `boundary.py:874-976` |
| PS-4 | Recovery verified | ✅ | `test_memory_boundary_lifecycle.py:83,100` |
| PS-5 | Persistence tests pass | ✅ | 23/23 in `tests/memory/` |

### Replay (RP-1…RP-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| RP-1 | Replay capture implemented | ✅ | `capture_replay_inputs()`, `boundary.py:978-1010` |
| RP-2 | Replay reconstruction implemented | ✅ | `select_for_replay()` deterministic ordering, `boundary.py:1012-1038` |
| RP-3 | Replay execution implemented | ✅ | principal sequence phase 4 |
| RP-4 | Replay validation implemented | ✅ | `validate_replay()` identity-continuity check, `boundary.py:1040-1095` |
| RP-5 | Replay tests pass | ✅ | `test_memory_boundary_lifecycle.py:121-184` + principal sequence |

### Lifecycle (LF-1…LF-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| LF-1 | ADR-0113 lifecycle realised | ✅ | states/transitions/revocation/deletion/expiration, `boundary.py:172-236, 1097-1176` |
| LF-2 | Lifecycle state persistence verified | ✅ | `test_memory_boundary_lifecycle.py:71` |
| LF-3 | Lifecycle recovery verified | ✅ | `:83` (recovered transition), `:100` (loud rejection) |
| LF-4 | Lifecycle replay verified | ✅ | `:121-155` (selection under lifecycle metadata) |
| LF-5 | Lifecycle tests pass | ✅ | 10 lifecycle tests pass |

### Architecture protection (AR-1…AR-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| AR-1 | ADR-0110 preserved | ✅ | Boundary Ownership Verification Report; one-way dependency verified |
| AR-2 | ADR-0111 preserved | ✅ | dual identity, no family coupling; `test_memory_boundary_identity_carriage.py` |
| AR-3 | ADR-0113 preserved | ✅ | structural lifecycle invariants; hibernation exclusion tested |
| AR-4 | ADR-0114 preserved | ✅ | honest declarations; derived replay-survivability; loud failure |
| AR-5 | No authority violations introduced | ✅ | no GOV/trust/maturity/admission code anywhere in E:11 changes |

### Evidence (E11-EVD-1…E11-EVD-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| E11-EVD-1 | Source evidence produced | ✅ | file:line citations throughout the seven companion reports |
| E11-EVD-2 | Test evidence produced | ✅ | `python -m pytest tests/memory/ -q` → 23 passed; `tests/unit -k memory` → 699 passed |
| E11-EVD-3 | Runtime evidence produced | ✅ | persisted on-disk store assertions (E-R), principal sequence phases |
| E11-EVD-4 | Replay-survivability evidence produced | ✅ | Replay Survivability Assessment + principal sequence |
| E11-EVD-5 | Evidence package recorded | ✅ | eight E:11 deliverables recorded in the ECOS-E history root |

### Validation (VAL-1…VAL-5)

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| VAL-1 | End-to-end persistence demonstrated | ✅ | principal sequence phase 1 |
| VAL-2 | End-to-end recovery demonstrated | ✅ | principal sequence phase 3 |
| VAL-3 | End-to-end replay demonstrated | ✅ | principal sequence phase 4 |
| VAL-4 | Replay surviving persisted state demonstrated | ✅ | across simulated process termination, file-backed provider only |
| VAL-5 | Trust-audit reassessment inputs produced | ✅ | `governance_facts()` + `assess_replay_survivability()`; Replay Survivability Assessment |

**Matrix total: 35/35 satisfied.**

## Successor inputs

- **E:11 authority disposition** — acceptance of this package is an authority act, not self-declared.
- **ECOS-E:10 trust-audit rerun** — inputs in the Replay Survivability Assessment; expected material differences: Replay-Survivable, Identity Continuity, Recovery Evidence, Persistence Evidence.
- **E:8E roadmap Phase 1 (F-8A-1 repair)** — route through `MemoryBoundary.promote()`/`persist()` now that the surface exists.
- **E:11+ implementation sweep** — capability projection, namespace enforcement, delete realisation, retention enforcement remain future work.
