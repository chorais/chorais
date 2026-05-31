# Trace Minimum Contract (X.5.2.7.1)

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)

## Purpose

This specification defines the minimum canonical contract for expansion trace output.
It is the compatibility surface consumed by X.5.3 canonicalisation and governance tooling.

## Canonical Schema

### ExpansionTrace

```json
{
  "events": [TraceEvent]
}
```

### TraceEvent Required Fields

Every event must include the fields below.

| Field | Type | Required | Description |
|---|---|---|---|
| kind | string | yes | Canonical event type: overlay_application, expansion_application, inheritance_application, metadata_resolution, expansion_cycle_detected |
| target_path | string | yes | Canonical semantic path of the affected entity |
| details | object | yes | Lexicographically sorted dictionary of event details |
| group | string | yes | Deterministic group key: overlay, expansion, inheritance, metadata, cycle |

### TraceEvent Optional-Nullable Fields

The fields below are required to exist in serialized output and may be null.

| Field | Type | Required | Description |
|---|---|---|---|
| ast_path | string or null | yes | Source AST path when available |
| origin | string or null | yes | Origin marker such as overlay or expansion source |
| semantic_context | object or null | yes | Additional semantic context for governance and diagnostics |

## Canonical Ordering

Trace events must be sorted by the tuple:

1. group
2. target_path
3. kind
4. details (sorted key/value signature)
5. origin

Ordering must be deterministic and stable across Python versions, AST declaration order, and repeated runs.

## Grouping Rules

Each event must belong to exactly one allowed group.

| Group | Allowed kinds |
|---|---|
| overlay | overlay_application |
| expansion | expansion_application |
| inheritance | inheritance_application |
| metadata | metadata_resolution |
| cycle | expansion_cycle_detected |

No other group values are allowed in final trace output.

## Invariants

1. Required fields are present and non-null where specified.
2. Optional-nullable fields are always present in serialization.
3. Events are deterministically ordered.
4. Duplicate events by (kind, target_path, details) are removed.
5. Every target_path must resolve to a valid expanded semantic location.
6. details keys are lexicographically sorted.
7. Trace must not reference unresolved macro directives.

## Compatibility Guarantees

1. Backward compatibility:
Existing fields must not be removed or renamed.
2. Forward compatibility:
Consumers should ignore unknown fields.
3. Ordering compatibility:
Ordering rules are stable unless changed via a major contract bump.
4. Grouping compatibility:
Group vocabulary is fixed unless explicitly extended by contract revision.

## Maintenance Rules

1. Any new trace kind must be mapped to an allowed group.
2. Contract tests in tests/scena/expansion/test_trace_contract_x5207_1.py must pass before merge.
3. X.5.2.9 snapshots lock the serialized trace behavior.
