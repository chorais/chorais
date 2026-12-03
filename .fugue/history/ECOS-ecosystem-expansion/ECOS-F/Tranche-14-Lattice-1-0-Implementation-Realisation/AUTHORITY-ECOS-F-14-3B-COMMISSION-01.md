# AUTHORITY-ECOS-F-14-3B-COMMISSION-01
## CLI Operability and Object Lifecycle Realisation

| | |
|---|---|
| Authority | ECOS Authority |
| Act ID | AUTHORITY-ECOS-F-14-3B-COMMISSION-01 |
| Parent Workstream | WS-14-C |
| Status | COMMISSIONED |

## Purpose

Realise the operational layer required for Lattice 1.0 usability and provider independence.

This work package exists to prove that Lattice functions as an operator-facing platform rather than solely an implementation substrate.

## Scope

### Provider Operations

Implement and demonstrate:

- Provider Discovery
- Provider Configuration
- Provider Verification
- Provider Switching

for: Filesystem · SQLite · Postgres

### Assertion Lifecycle

Implement: Create · Read · Update · Retire · Query · Import · Export · Verify

### Perspective Lifecycle

Implement: Create · Read · Update · Query · Import · Export · Verify

### Lens Lifecycle

Implement: Create · Read · Update · Query · Verify

### Engram Lifecycle

Implement: Create · Read · Update · Query · Verify

## Required Deliverables

- **F14-3B-D1** — Provider Selection & Configuration
- **F14-3B-D2** — Provider Compatibility Verification
- **F14-3B-D3** — Assertion Lifecycle Commands
- **F14-3B-D4** — Perspective Lifecycle Commands
- **F14-3B-D5** — Lens Lifecycle Commands
- **F14-3B-D6** — Engram Lifecycle Commands
- **F14-3B-D7** — Import & Export Capability
- **F14-3B-D8** — Multi-Provider Verification Estate
- **F14-3B-D9** — End-User Workflow Demonstrations

## Strong Acceptance Criteria

- **AC-B3-1** — All lifecycle operations execute through the CLI.
- **AC-B3-2** — Operator workflows run against all three providers.
- **AC-B3-3** — Created objects become addressable.
- **AC-B3-4** — Created objects become registry-discoverable.
- **AC-B3-5** — Imported objects become queryable.
- **AC-B3-6** — Exported objects can be re-imported successfully.
- **AC-B3-7** — Provider changes require configuration only.
- **AC-B3-8** — No source-code edits are required to switch providers.
- **AC-B3-9** — Golden, dark and integration tests exist.
- **AC-B3-10** — A documented end-to-end workflow demonstrates: Create Assertion · Create Perspective · Create Lens · Query Objects · Resolve Addresses · Export Data · Import Data · Verify Results.
- **AC-B3-11** — The operator workflow succeeds on Filesystem, SQLite and Postgres.
- **AC-B3-12** — The Authority can conclude that **Lattice 1.0 is operable by an end user** without reference to implementation internals.

## Authority Intent

WS-14-A proved registry.

WS-14-B proved topology and addressability.

**WS-14-C must prove operability.**

Lattice 1.0 is not achieved until a user can create, manage, move, discover and verify real lattice objects through the supported provider estate.
