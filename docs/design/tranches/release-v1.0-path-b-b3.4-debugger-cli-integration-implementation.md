# B3.4 Debugger CLI Integration (Implementation)

Category: Tranches
Related: docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md | docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md | docs/adr/0080-debugger-cli-integration.md | docs/audit/release-v1.0-path-b-sidas.md | chorais/cli/main.py | chorais/cli/debug_cli.py
Status: Implemented
Lane: B3 - Runtime Tooling and Observability
Date: 2026-05-31

## 1. Scope

B3.4 implements the Runtime Debugger CLI command surface designed in B3.3.

Implemented code surface:
- chorais/cli/debug_cli.py
- chorais/cli/main.py
- pyproject.toml (script alias)

Out of scope for B3.4:
- new tests (deferred to B3.4.1)
- user documentation (deferred to B3.4.1)

## 2. Command Implementation Notes

Implemented session commands:
- chorais debug <assembly-or-chorus>
- debug.attach
- debug.detach
- debug.quit

Implemented stepping commands:
- step
- step-in
- step-out
- step-over
- step-to-evaluator
- step-to-runtime
- step-to-distributed
- step-to-error

Implemented breakpoint commands:
- break add <location>
- break add --metadata <key>=<value>
- break add --conditional <expr>
- break remove <id>
- break list
- break clear

Implemented snapshot commands:
- snapshot
- snapshot show <id>
- snapshot diff <id1> <id2>

Implemented replay and determinism commands:
- replay align <trace>
- replay diff
- replay drift
- determinism show

Implemented distributed commands:
- distributed lanes
- distributed next
- distributed diff

Implemented envelope inspection commands:
- inspect envelope
- inspect evaluator
- inspect runtime
- inspect distributed
- inspect error

## 3. Dispatcher Notes

- command parsing is centralized in `_dispatch_line`
- command routing maps deterministically to `RuntimeDebuggerSessionV1.dispatch` and pane projections
- unknown commands return canonical deterministic diagnostic payloads
- no command path silently suppresses exceptions

## 4. Output Formatting Notes

Implemented render pipeline in `OutputRenderer`:
- table mode with stable columns and deterministic row ordering
- JSON mode with canonical key sorting
- NDJSON mode for machine consumption

Deterministic output rules:
- all outputs pass through canonicalization helpers
- dictionary keys are sorted
- lane and breakpoint listings are stable-sorted
- diff surfaces preserve stable path ordering from debugger engine

## 5. Determinism Notes

- CLI does not implement independent stepping/breakpoint logic
- CLI delegates to B3.2 engines and reports engine outputs deterministically
- mismatch-gated stepping is exposed via `--allow-cross-mismatch`
- digest surfaces are surfaced without transformation in `determinism show`

## 6. Distributed Semantics Notes

- lane model is consumed from debugger distributed pane/engine
- lane ordering is deterministic and stable in table/json/ndjson outputs
- distributed diff reports runtime vs replay lane event IDs deterministically
- distributed next binds directly to debugger distributed stepping boundary

## 7. Replay Alignment Notes

- replay align loads trace JSON and binds `session.replay_event_chain`
- replay drift exposes mismatch-domain classification surfaces
- replay diff uses canonical envelope diff from replay alignment engine
- no replay equivalence semantics are altered by CLI logic

## 8. Error and Recovery Notes

- error inspection command builds canonical error envelope from current event metadata
- error chain surfaces include family/code/origin/transition and determinism fields when present
- stepping commands preserve runtime error/recovery progression semantics from debugger session

## 9. Governance Boundary Compliance Notes

Confirmed in B3.4 implementation:
- no scena/IR/EffectiveIR modifications
- no evaluator/provider/runtime-loop semantic modifications
- CLI-only implementation with stdout/stderr output surfaces
- no external network I/O introduced
- no Path A surface mutation

## 10. Validation Notes (Implementation Smoke)

Executed targeted smoke commands:
- `python -m chorais.cli.main debug examples/chord/basic.chord --cmd "step-to-error" --format json`
- `python -m chorais.cli.main debug examples/chord/basic.chord --cmd "break add --metadata stage_id=runtime" --format json`
- `python -m chorais.cli.main debug examples/chord/basic.chord --cmd "inspect envelope" --format json`

All commands returned deterministic structured output and exited successfully.

## 11. B3.4.1 Golden, Dark, and User Documentation Completion

Date: 2026-05-31
Status: Implemented (Implementation fix-forward)

### 11.1 Golden CLI Test Coverage

Implemented in:
- `tests/unit/test_runtime_debugger_cli_b341_golden.py`

Coverage includes:
- deterministic session lifecycle startup/attach/detach/quit behavior
- deterministic stepping command outputs across all stepping families
- deterministic breakpoint add/list/remove/clear behavior across supported breakpoint surfaces
- deterministic snapshot create/show/diff behavior with canonical digest assertions
- deterministic replay align/diff/drift and determinism show surfaces
- deterministic distributed lanes/next/diff command surfaces
- deterministic envelope inspection surfaces for envelope/evaluator/runtime/distributed/error

### 11.2 Dark CLI Test Coverage

Implemented in:
- `tests/unit/test_runtime_debugger_cli_b341_dark.py`

Coverage includes:
- replay ordering drift and mismatch-domain stability assertions
- digest mismatch behavior for determinism surfaces
- distributed drift/divergence and reconcile/commit mismatch handling
- invalid envelope surfaces (missing persona/capability and determinism/distributed markers)
- overlapping/conflicting breakpoint behavior and deterministic hit ordering
- mismatch-gated cursor behavior under replay divergence

### 11.3 User Documentation

Implemented in:
- `docs/user/runtime-debugger-cli-guide.md`

Guide includes:
- session startup and lifecycle commands
- stepping, breakpoints, snapshots, replay/determinism, distributed, and inspection commands
- drift and mismatch-domain interpretation
- distributed lineage interpretation
- error/recovery operator workflow
- golden and dark examples for each required command family

### 11.4 Validation Evidence

- `pytest tests/unit/test_runtime_debugger_cli_b341_golden.py tests/unit/test_runtime_debugger_cli_b341_dark.py -q` -> 20 passed

## 12. B3.4.FIX Determinism and Boundary Compliance Fix-Forward

Date: 2026-05-31
Status: Implemented (Prompt B fix-forward)

### 12.1 Deterministic Session Identifier Fix

Implemented in:
- `chorais/cli/debug_cli.py`

Fix:
- replaced process-randomized Python `hash(...)` session id behavior with canonical JSON plus SHA-256 digest token generation
- session token generation is deterministic across processes for equivalent session metadata

### 12.2 Canonical Distributed Lane Ordering Fix

Implemented in:
- `chorais/cli/debug_cli.py`

Fix:
- enforced canonical lane order for distributed outputs:
	- partition
	- lease
	- commit
	- reconcile
	- replay_collector
	- distributed_error_reconcile
- removed lane-lexical ordering drift from `distributed lanes`

### 12.3 CLI Boundary Enforcement Fix

Implemented in:
- `pyproject.toml`
- `chorais/cli/main.py`

Fix:
- `chord` script now resolves to `chord.cli:main` (language root)
- `chorais` remains runtime root and no longer identifies as `prog="chord"`
- `chorais` command surface is runtime-oriented and excludes language-only formatting/lint/explain/graph surfaces

### 12.4 Design Alignment Decisions

Implemented design/documentation alignment:

- `commands`/`introspect`/`format` are canonized utility commands
- universal `--quiet` requirement is explicitly removed for v1 in favor of deterministic json/ndjson surfaces

### 12.5 Test Surface Expansion and Validation Evidence

Expanded tests in:
- `tests/unit/test_runtime_debugger_cli_b341_golden.py`

Added deterministic coverage for:
- table determinism
- ndjson determinism
- unknown-command deterministic error envelope
- deterministic session token behavior across subprocess invocations
- explicit canonical distributed lane ordering assertions

Validation evidence:

- `pytest tests/unit/test_runtime_debugger_cli_b341_golden.py tests/unit/test_runtime_debugger_cli_b341_dark.py -q` -> 24 passed
