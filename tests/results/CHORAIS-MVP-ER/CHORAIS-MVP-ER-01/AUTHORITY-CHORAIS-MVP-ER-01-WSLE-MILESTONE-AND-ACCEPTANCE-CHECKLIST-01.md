# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-MILESTONE-AND-ACCEPTANCE-CHECKLIST-01
Proposed Language Evolution Milestone Structure and Workstream Completion Gates

Authority: figurativelycthulhu
Executor: Zed
Classification: Milestone planning and acceptance framework
Status: PROVISIONAL PENDING LE-M0

## 1. Milestone structure

| Milestone | Scope | Required output |
|---|---|---|
| LE-M0 | Entry and language-contract assessment | Ratified implementation boundaries |
| LE-M1 | Computed indexing | Typed, deterministic evaluated indexing |
| LE-M2 | Immutable define | Wider-scope single-assignment publication |
| LE-M3 | Bounded for each | Reuse or extension of accepted with semantics |
| LE-M4 | Authored on error | WS-7-compatible error handling |
| LE-M5 | Final integration | Documentation, production conformance, regression and closure |

This is a planning allocation, not automatic implementation authority.

LE-M0 may recommend combining, splitting or reordering milestones where the evidence justifies it.

## 2. Milestone acceptance checklist

### LE-M1: Computed indexing

- Existing literal indexing preserved.
- Evaluated integer indices supported.
- Boolean indices rejected.
- Non-integer indices rejected.
- Out-of-range access classified.
- Missing collection classified.
- Nested indexing deterministic.
- WS-3 resolver reused.
- Governance/replay preserved.
- Production execution demonstrated.

### LE-M2: Immutable define

- Publication scope defined.
- Single-assignment enforced.
- Shadowing rules established.
- Publication conflicts rejected.
- Parallel publication hazards controlled.
- Loop-overwrite prohibited.
- Publication provenance recorded.
- Journal/replay supported.
- Frozen binding contracts preserved.
- Production execution demonstrated.

### LE-M3: Bounded for each

- Existing with behaviour preserved.
- Overlap with with resolved.
- Finite collections supported.
- Immutable current-item binding.
- Current-item field references supported.
- Optional ordinal/index binding specified.
- Empty collection behaviour deterministic.
- Nested iteration scope isolated.
- Maximum iteration bounds enforced.
- No implicit parallelism.
- Per-iteration error attribution.
- Per-iteration governance admission.
- Per-iteration evidence journalled.
- Replay without reinvocation.
- Production execution demonstrated.

### LE-M4: Authored on error

- Pause #12 disposition recorded.
- Existing ON_ERROR contract preserved.
- Canonical error matching defined.
- Original diagnostic identity preserved.
- Governance refusal precedence preserved.
- Handler selection deterministic.
- No implicit retry/recovery.
- Handler evidence journalled.
- Replay reconstructs handler selection.
- Production execution demonstrated.

### LE-M5: Final integration

- All authorised language features accepted.
- Unsupported constructs remain fail-closed.
- Parser/generated artifacts reconciled.
- Mandatory full-unit regression completed.
- XM8 drift fully attributed.
- M7 pins preserved.
- WS-7 contracts preserved.
- Existing D2 behaviour preserved.
- Documentation and examples updated.
- FM-M9 production-conformance register complete.
- All residuals successor-owned.
- Workstream closure recommendation returned.

## 3. Mandatory milestone-end controls

Every implementation milestone SHALL:

- Verify its certified-surface grant.
- Execute its specific positive fixtures.
- Execute typed negative-path fixtures.
- Verify governance and refusal.
- Verify deterministic replay where applicable.
- Run targeted regression.
- Reconcile XM8/M7 drift.
- Produce an acceptance matrix.
- Return GREEN / AMBER / RED.
- Stop before the next milestone.

Grammar changes SHALL trigger the applicable parser-regeneration and full-regression requirements.

### Explicit exclusions

The following are not ordinary WS-LE implementation tasks:

- Mutable variables.
- Unbounded loops.
- General arithmetic without separate authority.
- DX defaults architecture.
- GOV profile/posture implementation.
- Routing convergence.
- General EMR remediation outside the language feature's necessary evidence contract.

End of Authority Instrument.

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-MILESTONE-AND-ACCEPTANCE-CHECKLIST-01
