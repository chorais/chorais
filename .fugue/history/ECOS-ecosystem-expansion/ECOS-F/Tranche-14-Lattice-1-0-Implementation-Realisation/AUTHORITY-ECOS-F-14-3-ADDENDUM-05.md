# AUTHORITY-ECOS-F-14-3-ADDENDUM-05
## Canonical End-to-End Acceptance Demonstration

| | |
|---|---|
| Authority | ECOS Authority |
| Act ID | AUTHORITY-ECOS-F-14-3-ADDENDUM-05 |
| Parent Commission | AUTHORITY-ECOS-F-14-3-COMMISSION-01 |
| Status | ACTIVE ADDENDUM |

## Purpose

Provide a single executable workflow capable of being run:

- As automated tests.
- As CLI scripts.
- As human walkthroughs.

**The same workflow must validate the same behaviours.**

## Scenario A — Filesystem Provider

```
lattice provider use filesystem

lattice assertion create sample-assertion
lattice perspective create sample-perspective
lattice lens create sample-lens
lattice engram create sample-engram

lattice query assertion:sample-assertion
lattice resolve assertion:sample-assertion

lattice export assertion:sample-assertion --out assertion.json

lattice assertion retire sample-assertion

lattice import assertion assertion.json

lattice verify assertion:sample-assertion
```

Expected result: **PASS**

## Scenario B — SQLite Provider

Repeat Scenario A. Expected result: **PASS**, behaviour equal to Filesystem.

## Scenario C — Postgres Provider

Repeat Scenario A. Expected result: **PASS**, behaviour equal to Filesystem.

## Verification Criteria

The following must succeed for every provider:

| ID | Criterion |
|---|---|
| E2E-1 | Object creation |
| E2E-2 | Registry registration |
| E2E-3 | Address assignment |
| E2E-4 | Discovery |
| E2E-5 | Resolution |
| E2E-6 | Verification |
| E2E-7 | Export |
| E2E-8 | Import |
| E2E-9 | Retirement |
| E2E-10 | Round-trip integrity |

## Test Suite Requirement

An equivalent automated verification suite must be created:

- `TestFilesystemEndToEnd`
- `TestSQLiteEndToEnd`
- `TestPostgresEndToEnd`

and each test must execute the same behavioural sequence as the CLI workflow.

## Authority Intent

WS-14-C shall not be considered complete because commands exist.

WS-14-C shall only be considered complete when an operator can: install Lattice, select a provider, create objects, discover objects, resolve objects, verify objects, move objects, and manage objects through supported interfaces.

**The executable tests and the CLI workflows must prove the same behaviour.**

This gives the review team a concrete, repeatable "Lattice 1.0 operability" demonstration rather than a collection of individual command checks.
