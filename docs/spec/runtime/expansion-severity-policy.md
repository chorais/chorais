# Expansion Severity Policy (X.5.2.8.1)

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)

## Purpose

This document defines deterministic severity resolution for expansion diagnostics.
The goal is to keep severity classification stable, auditable, and regression-safe.

## Canonical Policy Table

Severity is assigned by prefix match in policy order.

| Prefix | Severity |
|---|---|
| SCENA_EXPANSION_DEPRECATED_ | warning |
| SCENA_SEVERITY_POLICY_ | warning |
| SCENA_OVERLAY_ | error |
| SCENA_EXPANSION_CYCLE_ | error |
| SCENA_INHERITANCE_CYCLE | error |
| SCENA_EXPANSION_ | error |
| SCENA_INHERITANCE_ | error |
| SCENA_METADATA_ | error |
| SCENA_DETERMINISM_ | error |

Unknown prefixes fall back to `error`.

## Rules

1. Every new expansion error code must use an existing governed prefix or add a new explicit table entry.
2. Prefix ordering matters; specific prefixes must be listed before broad families.
3. Severity inference by string heuristics is forbidden.
4. Unmapped codes must emit `SCENA_SEVERITY_POLICY_MISSING` with severity `warning`.

## Maintenance Requirements

1. Update `SEVERITY_POLICY` in `chorais/scena/expansion/errors.py` whenever new error families are introduced.
2. Add or update tests in `tests/scena/expansion/test_severity_policy_x5208_1.py` for new prefixes.
3. Keep this file in sync with policy changes before merge.

## Regression Locking

X.5.2.9 snapshots lock severity behavior so future drift is detected immediately.
