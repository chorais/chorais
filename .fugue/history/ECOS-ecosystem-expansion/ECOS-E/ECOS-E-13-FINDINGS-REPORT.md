# ECOS-E:13 — Findings Report

**Work Unit:** ECOS-E:13
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

ECOS-E:13 — Capability Consumption & Runtime Integration. This report
records the tranche outcome, the full acceptance matrix and findings of
record. It performs no governance determination; the tranche awaits
authority disposition.

## Executive Summary

ECOS-E:13 moved the Memory subsystem from **inspectable capability** to
**consumable capability**. A new module, `chorais/memory/capability_runtime.py`
(~1,960 lines), realises the ADR-0114 negotiation lifecycle, the ECOS-E:9
selection model, registry-grounded provider resolution, controlled-grammar
condition evaluation, capability-gated consumption and a total explicit
failure model, integrated with the E:11 Memory Boundary through
`CapabilityAwareMemoryRuntime`.

The commission's special assessment succeeded: capability-aware runtime
selection does not invalidate the E:11 outcomes — persist → process
termination → recreation → recovery → replay → identity continuity was
demonstrated end to end through the dedicated file-based persistent test
provider, under capability-aware resolution, condition evaluation and
gated consumption.

No existing memory module was modified — boundary, registry, projection and
pipeline surfaces are consumed read-only; no ADR action is required; no GOV
concern was implemented.

## Acceptance Matrix

### Negotiation

| ID | Requirement | Status |
|----|-------------|--------|
| NEG-1 | Negotiation implemented | ✓ |
| NEG-2 | Required capabilities supported | ✓ |
| NEG-3 | Preferred capabilities supported | ✓ |
| NEG-4 | Optional capabilities supported | ✓ |
| NEG-5 | Negotiation tests pass | ✓ |

### Selection

| ID | Requirement | Status |
|----|-------------|--------|
| SEL-1 | Selection implemented | ✓ |
| SEL-2 | Capability-aware selection implemented | ✓ |
| SEL-3 | Fallback selection implemented | ✓ |
| SEL-4 | Selection explanations available | ✓ |
| SEL-5 | Selection tests pass | ✓ |

### Resolution

| ID | Requirement | Status |
|----|-------------|--------|
| RES-1 | Resolution implemented | ✓ |
| RES-2 | Provider identity honoured | ✓ |
| RES-3 | Condition-aware resolution implemented | ✓ |
| RES-4 | Resolution diagnostics produced | ✓ |
| RES-5 | Resolution tests pass | ✓ |

### Conditions

| ID | Requirement | Status |
|----|-------------|--------|
| COND-1 | Condition evaluation implemented | ✓ |
| COND-2 | Configuration conditions evaluated | ✓ |
| COND-3 | Deployment conditions evaluated | ✓ |
| COND-4 | Continuity conditions evaluated | ✓ |
| COND-5 | Condition tests pass | ✓ |

### Consumption

| ID | Requirement | Status |
|----|-------------|--------|
| CON-1 | Capability consumption implemented | ✓ |
| CON-2 | Capability absence handled | ✓ |
| CON-3 | Capability mismatch handled | ✓ |
| CON-4 | Consumption diagnostics produced | ✓ |
| CON-5 | Consumption tests pass | ✓ |

### Failure Model

| ID | Requirement | Status |
|----|-------------|--------|
| FAIL-1 | Negotiation failures loud | ✓ |
| FAIL-2 | Condition failures loud | ✓ |
| FAIL-3 | Capability failures loud | ✓ |
| FAIL-4 | Diagnostic paths tested | ✓ |
| FAIL-5 | Silent degradation prevented | ✓ |

### Integration

| ID | Requirement | Status |
|----|-------------|--------|
| INT-1 | Boundary integration complete | ✓ |
| INT-2 | Provider integration complete | ✓ |
| INT-3 | Replay integration verified | ✓ |
| INT-4 | Recovery integration verified | ✓ |
| INT-5 | End-to-end runtime tests pass | ✓ |

**35 / 35 acceptance requirements satisfied.**

## Validation record

- `tests/memory/test_capability_runtime.py` — 61 tests, all passing
  (covers NEG, SEL, RES, COND, CON, FAIL, INT areas plus the special
  assessment).
- `tests/memory/` — 108 tests passing (47 pre-existing + 61 new);
  no regression.
- `tests/unit -k memory` — 699 passing (baseline held).
- Type diagnostics clean on both new files.
- Test providers: inline test-only dummies (full-surface, read-only,
  no-filters, declared-without-mechanics, condition-declaring) plus the
  E:11 `FilePersistentMemoryProvider` and a test-local declarative delete
  variant. No external infrastructure required.

## Findings of record

- **INV-E13-1** — The ADR-0114 negotiation model is directly implementable
  without interpretation gaps: the lifecycle phases, strengths and
  fallback rule mapped one-to-one onto runtime machinery.
- **INV-E13-2** — Derived-property rejection at requirement *construction*
  (before any provider is consulted) is the correct enforcement point for
  ADR-0114 Determination 6: replay-survivability cannot even enter
  negotiation.
- **INV-E13-3** — Provider-declared prose conditions (the file provider's
  `durability_conditions`) are UNEVALUABLE under any sufficiently small
  total grammar. This is correct behaviour: the controlled grammar
  (key=value / key!=value / key / !key) is total and machine-evaluable;
  prose is surfaced loudly (E13-CND-002) and never guessed.
- **INV-E13-4** — Non-scope discipline had a concrete implementation
  consequence: an unsatisfied *provider-declared* condition must not reject
  resolution (that would be an admissibility act). The resolver surfaces
  `E13-RES-005` warnings and resolves; only *caller-stated* requirements
  fail resolution loudly.
- **INV-E13-5** — The file provider's `delete_json` mechanics exist without
  a `supports_delete` declaration; the consumption gate correctly fails
  delete loudly against it (INV-9-12 closure verified from both directions:
  declared-without-mechanics and mechanics-without-declaration).
- **INV-E13-6** — Capability-aware wrapping of boundary flows required no
  boundary modification: persist/recover/replay route through the boundary
  unchanged; only retrieval and write are consumed as gated capabilities on
  those paths, and replay support remains structurally non-consumable.
- **INV-E13-7** — `MemoryRegistry.register_*_backend` accepts backend-style
  providers whose type does not satisfy the legacy `MemoryAdapter` ABC
  annotation; the E:13 tests carry targeted `# type: ignore[arg-type]`
  comments. Recorded as pre-existing registry typing looseness for future
  implementation-sweep attention — no runtime defect observed.

## Special Assessment outcome

Replay capability validation (commission requirement): **demonstrated**.
The E:10 trust-audit inputs affected by E:11 (replay-survivability, identity
inputs, recovery evidence, replay evidence) remain intact under
capability-aware runtime selection; `test_int_5_special_assessment_replay_capability_validation`
is the tranche's evidence of record for reassessment inputs.

## Deliverables

- Capability Negotiation Report
- Capability Selection Report
- Provider Resolution Report
- Capability Consumption Report
- Condition Evaluation Report
- Runtime Integration Report
- Explicit Failure Model Report
- ADR Impact Assessment
- This Findings Report
