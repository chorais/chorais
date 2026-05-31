# ADR-0080: Debugger CLI Integration

Category: ADRs
Related: docs/adr/0079-runtime-debugger-v1.md | docs/design/tranches/release-v1.0-path-b-b3.3-debugger-cli-integration-design.md | docs/design/tranches/release-v1.0-path-b-b3.2-runtime-debugger-v1-implementation.md | docs/user/runtime-debugger-v1-guide.md | docs/audit/release-v1.0-path-b-sidas.md
Status: Accepted (Design)
Date: 2026-05-31

## Context

Path B B3.2 delivered Runtime Debugger v1 engines and deterministic semantics. Path B B3.3 requires a CLI integration that exposes the debugger reliably for developers without changing runtime semantics or weakening replay/determinism guarantees.

Without a formal CLI ADR:
- command grammar can drift across implementations
- output formats may become unstable and non-auditable
- replay/distributed/error inspection surfaces can diverge from debugger engine truth

## Decision

Adopt a deterministic CLI integration rooted at `chorais debug` with:

1. direct mapping to `RuntimeDebuggerSessionV1` dispatch and pane projections,
2. canonical command grammar for stepping, breakpoints, snapshots, replay/determinism, distributed views, and envelope inspection,
3. deterministic output schemas supporting table/json/ndjson rendering,
4. replay mismatch-gated stepping model with explicit override,
5. explicit governance boundaries preventing semantic mutation and external I/O.

## Boundaries

In scope:
- CLI command model and lifecycle
- deterministic render model and UX diagnostics
- replay/distributed/error/envelope visibility model
- design-time test planning for follow-on implementation

Out of scope:
- runtime loop semantics changes
- scena/IR/EffectiveIR changes
- evaluator/provider execution logic changes
- networked debugger transport
- persistent debugger daemon requirement

## UX Principles

- deterministic by default
- concise human view, complete machine view
- explicit mismatch and drift signaling
- no hidden state transitions
- stable help and error contracts

## Determinism, Replay, and Distributed Notes

Determinism:
- canonical key ordering and stable row ordering are mandatory
- equivalent traces must produce equivalent CLI outputs

Replay:
- replay alignment and drift reporting are first-class commands
- stepping cannot cross mismatch boundaries unless explicitly acknowledged

Distributed:
- lane ordering uses logical_time, then event_id, then event_index
- lane families align with debugger distributed model: partition, lease, commit, reconcile, replay collector

## Alternatives Considered

1. Build an ad-hoc CLI wrapper with minimal schema constraints.
- Rejected: high risk of output drift and audit inconsistency.

2. Build a networked daemon-first debugger interface.
- Rejected: exceeds governance boundary and introduces unnecessary operational complexity for v1.

3. Expose only JSON APIs and rely on external tools for UX.
- Rejected: poor default developer experience and inconsistent command discoverability.

## Consequences

Positive:
- deterministic and auditable operator interface
- direct contract continuity from debugger engine to CLI output
- clear implementation target for B3 follow-on tranches

Trade-offs:
- stricter output schema discipline
- reduced flexibility for informal command aliases

## Compliance Notes

- preserves Path B governance constraints
- introduces no runtime semantic mutation
- introduces no external I/O beyond stdout/stderr
- remains contract-consumptive and debugger-only

## B3.4 Implementation Record

Status update: Implemented for Path B B3.4 Debugger CLI Integration.

Implemented modules:

- `chorais/cli/debug_cli.py`
- `chorais/cli/main.py` (`debug` subcommand wiring)
- `pyproject.toml` (`chorais` script alias)

Implemented capabilities:

- deterministic debugger CLI entrypoint for assembly/chord inputs
- deterministic interactive and one-shot command dispatch surfaces
- stepping, breakpoint, snapshot, replay/determinism, distributed, and inspection commands
- deterministic output rendering pipeline for table/json/ndjson modes
- deterministic command diagnostics and help/introspection surfaces

Implementation boundary notes:

- no runtime-loop or compiler semantic mutations
- no evaluator/provider behavior changes
- no external network I/O introduced
- CLI remains tooling-only and contract-consumptive

## B3.4.1 Golden/Dark Tests and User Documentation Record

Status update: Implemented for Path B B3.4.1.

Rationale:

- golden tests establish deterministic CLI behavior evidence for nominal command flows
- dark tests establish deterministic failure and divergence evidence for adverse conditions
- user documentation establishes stable operator guidance for command semantics and drift interpretation

Determinism, distributed, and replay notes:

- golden and dark suites assert stable output structures, field ordering, and command determinism
- replay drift and mismatch-domain reporting are validated for deterministic behavior
- distributed lane ordering and divergence reporting are validated for deterministic behavior

Documentation rationale:

- CLI guide provides complete command-family coverage for stepping, breakpoints, snapshots, replay/determinism, distributed, and inspection surfaces
- examples include nominal and adverse workflows to reduce operator ambiguity and improve audit traceability

## B3.4.FIX Determinism and Boundary Compliance Record

Status update: Implemented for Path B B3.4.FIX.

Determinism fixes:

- session token generation moved from process-randomized Python `hash(...)` behavior to canonical JSON plus SHA-256 digest
- distributed lane output ordering is explicitly canonicalized to fixed lane order

Boundary enforcement fixes:

- packaging split enforced so `chord` resolves to language CLI root and `chorais` resolves to runtime CLI root
- `chorais` parser identity and command surface are runtime-aligned
- `sutarti` placeholder root remains isolated and deterministic

Design-alignment decisions:

- utility commands `commands`/`introspect`/`format` are canonicalized for v1 interactive ergonomics
- universal `--quiet` requirement is removed for v1; deterministic machine output is provided via json/ndjson modes

Validation-note summary:

- golden test suite expanded for table/ndjson determinism, unknown-command envelope determinism, and cross-process session token stability
