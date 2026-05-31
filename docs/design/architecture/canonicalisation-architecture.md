# Canonicalisation Architecture — Governance Specification (X.5.3.0)

Category: [Architecture](README.md)
Related: [Diagrams](../diagrams/README.md) | [Specifications](../../spec/README.md)

**Status:** Governance-controlled  
**Version:** 1.0.0  
**Compatibility:** `CanonicalScena` schema v1; changes require GC approval and version bump  
**Implements:** X.5.3.0 — Canonicalisation Architecture & Data Model  
**Supersedes:** `CanonicalScena.from_expanded()` placeholder (deprecated by X.5.3.0)

---

## 1. Purpose

This document defines the **canonical architecture** for transforming an `ExpandedScena` into a `CanonicalScena`.  It covers:

- the canonical scena schema
- the canonical ordering rules
- the canonical normalisation rules
- the canonical serialisation requirements
- the canonical hashing requirements
- the compatibility surface and versioning policy

This document is the authoritative reference for all X.5.3 implementation tickets.

---

## 2. Pipeline Position

```
ExpandedScena      (X.5.2 output — macro-free, deterministically expanded)
    ↓  canonicalise()
CanonicalScena     (X.5.3 output — governance-safe normal form)
    ↓  compile()
ExecutionPlan      (X.5.4 input — runtime execution artifact)
```

The canonicalisation entry point is:

```python
from chorais.scena.canonicalisation.api import canonicalise

canon: CanonicalScena = canonicalise(expanded)
```

The `CanonicalScena.from_expanded()` placeholder constructor in `chorais/scena/canonical.py` is **deprecated** and must not be used in production code after X.5.3.0.

---

## 3. Canonical Scena Schema (v1)

### 3.1 Top-Level Fields

| Field            | Type                                 | Required | Notes                                                     |
|------------------|--------------------------------------|----------|-----------------------------------------------------------|
| `name`           | `str`                                | yes      | Scena identifier; preserved from `ExpandedScena`          |
| `schema_version` | `str`                                | yes      | Schema version string; default `"1.0.0"` (X.5.3.0.A)     |
| `scena_id`       | `str`                                | yes      | Stable runtime ID; populated by X.5.3.2 (default `""`)   |
| `version`        | `CanonicalVersion \| None`           | no       | Semantic version triple (major.minor.patch)               |
| `stages`         | `tuple[CanonicalStage]`              | yes      | Ordered by canonical stage index (see §4.1)               |
| `transitions`    | `tuple[CanonicalTransition]`         | yes      | Ordered by canonical transition index (see §4.2)          |
| `metadata`       | `CanonicalMetadata \| None`          | no       | Root-level canonical metadata                             |
| `trace`          | `tuple[CanonicalTraceEvent]`         | yes      | Canonical trace events; populated by X.5.3.3 (X.5.3.0.A) |
| `hash`           | `str`                                | yes      | Raw lowercase SHA-256 hex digest (64 chars, no prefix/tag); populated by X.5.3.6 (replaces `ordering_fingerprint` + `structure_fingerprint`) |
| `errors`         | `tuple[CanonicalError]`              | yes      | Canonical output errors (may be empty); populated by X.5.3.4 |

### 3.2 `CanonicalStage` Fields

| Field      | Type                           | Required | Notes                                                   |
|------------|--------------------------------|----------|---------------------------------------------------------|
| `id`       | `str`                          | yes | Canonical stable identifier: `"stage_{name}"` (v1)    |
| `name`     | `str`                          | yes | Stage name; preserved from `ExpandedStage`             |
| `type`     | `str`                          | yes | Stage type; preserved from `ExpandedStage`             |
| `config`   | `Mapping[str, Any]`            | yes | Config; keys sorted, values recursively normalised     |
| `metadata` | `CanonicalMetadata \| None`   | no  | Stage-level canonical metadata                         |
| `index`    | `int`                          | yes | Canonical index (0-based, assigned by §4.1 sort)      |
| `origin`   | `CanonicalOrigin`              | yes | Provenance chain                                       |
| `inputs`   | `tuple[CanonicalIO]`           | yes | Typed input ports; default `()` (X.5.3.0.A)           |
| `outputs`  | `tuple[CanonicalIO]`           | yes | Typed output ports; default `()` (X.5.3.0.A)          |

### 3.3 `CanonicalTransition` Fields

| Field       | Type                         | Required | Notes                                                      |
|-------------|------------------------------|----------|------------------------------------------------------------||
| `from_`     | `str`                        | yes      | Source stage name                                          |
| `to`        | `str`                        | yes      | Target stage name                                          |
| `type`      | `str`                        | yes      | Transition type; default `"default"` (X.5.3.0.A)          |
| `condition` | `str \| None`                | no       | Transition guard condition; `None` = unconditional        |
| `metadata`  | `CanonicalMetadata \| None`  | no       | Transition-level canonical metadata                       |
| `index`     | `int`                        | yes      | Canonical index (0-based, assigned by §4.2 sort)         |
| `origin`    | `CanonicalOrigin`            | yes      | Provenance chain                                          |

### 3.4 `CanonicalMetadata` Fields

| Field    | Type                | Required | Notes                                                  |
|----------|---------------------|----------|-------------------------------------------------------|
| `values` | `Mapping[str, Any]` | yes      | Keys sorted; values recursively normalised (see §5.1) |
| `schema` | `Mapping[str, Any] \| None` | no | Schema definition; keys sorted if present      |
| `errors` | `tuple[ScenaCanonicalisationError]` | yes | Metadata-level diagnostics             |

### 3.5 `CanonicalOrigin` Fields

| Field         | Type  | Required | Notes                                                   |
|---------------|-------|----------|---------------------------------------------------------|
| `source_type` | `Literal["ast", "overlay", "expansion", "inheritance"]` | yes | Origin classification |
| `source_name` | `str \| None` | no | Named source (overlay name, expansion name, etc.)  |
| `path`        | `str \| None` | no | Semantic path of origin                             |

### 3.6 `CanonicalVersion` Fields

| Field   | Type  | Required | Notes                          |
|---------|-------|----------|-------------------------------|
| `major` | `int` | yes      | Non-negative semantic major   |
| `minor` | `int` | yes      | Non-negative semantic minor   |
| `patch` | `int` | yes      | Non-negative semantic patch   |

### 3.7 `CanonicalIO` Fields  *(added X.5.3.0.A)*

Represents a typed I/O port on a `CanonicalStage`.

| Field      | Type                        | Required | Notes                                              |
|------------|-----------------------------|-|----------------------------------------------------||
| `name`     | `str`                       | yes | Port name; must be non-empty                       |
| `type`     | `str`                       | yes | Port type hint (e.g. `"DataFrame"`); must be non-empty |
| `metadata` | `CanonicalMetadata \| None` | no  | Optional port-level metadata                       |

### 3.8 `CanonicalTraceEvent` Fields  *(added X.5.3.0.A)*

A single event in the canonical execution trace. Trace events are ordered
by `(stage_id, event, timestamp)` (see §4.4).

| Field      | Type                | Required | Notes                                                  |
|------------|---------------------|----------|-------------------------------------------------------|
| `stage_id` | `str`               | yes      | Canonical stage ID; must be non-empty                  |
| `event`    | `str`               | yes      | Event name (e.g. `"stage_entered"`); must be non-empty |
| `timestamp`| `str`               | yes      | ISO-8601 timestamp string; must be non-empty           |
| `details`  | `Mapping[str, Any]` | yes      | Arbitrary detail map; keys sorted; default `{}`       |

### 3.9 `CanonicalError` Fields  *(added X.5.3.0.A)*

Schema-level error record propagated inside `CanonicalScena`. Distinct from
the pipeline-level `ScenaCanonicalisationError` (see §9).

| Field      | Type                             | Required | Notes                                                                |
|------------|----------------------------------|----------|---------------------------------------------------------------------|
| `severity` | `Literal["info","warning","error","fatal"]` | yes  | Canonical severity level; unknown inputs normalise to `"error"` |
| `code`     | `str`                            | yes      | Machine-readable error code; must be non-empty                      |
| `message`  | `str`                            | yes      | Human-readable message; must be non-empty                           |
| `details`  | `Mapping[str, Any]`              | yes      | Arbitrary detail map; keys sorted; default `{}`                     |

---

## 4. Canonical Ordering Rules

All ordering rules are deterministic and version-locked.  Any change to ordering rules requires a schema version bump and GC approval.

**Governance note:** ordering policy is centralised in
`chorais/scena/canonicalisation/ordering.py` and is a compatibility surface.

### 4.1 Stage Ordering

Sort key: `(index, name)` where `index` is assigned as `0, 1, 2, ...` in alphabetical name order.

**Rationale:** alphabetical name ordering is stable across AST reordering, independent of declaration position, and predictable for governance review.

**Exception:** where a scena explicitly declares a `stage_order` directive, that ordering takes precedence and is locked into `index` values by `StageNormalisationPass` (X.5.3.1).

### 4.2 Transition Ordering

Sort key: `(index, from_, to)` where `index` is assigned as `0, 1, 2, ...` sorted by `(from_, to)` alphabetically.

### 4.3 Metadata Key Ordering

All metadata `values` dicts are sorted by key (lexicographic, ascending).  This is applied recursively to all nested dict structures.

### 4.4 Trace Event Ordering

Canonical trace event ordering policy: `(stage_id, event, timestamp)` ascending.

### 4.5 Error Ordering

Canonical error ordering policy: `(severity, code, message)` ascending.

---

## 5. Canonical Normalisation Rules

### 5.1 Metadata Value Normalisation

All metadata values are recursively normalised:

- `dict` → keys sorted lexicographically; values recursively normalised
- `list` / `tuple` → elements recursively normalised; order preserved (lists are **not** sorted, as list order is semantic)
- `str`, `bool`, `None` → passed through unchanged
- `int` → passed through unchanged
- `float` → finite floats allowed; integral floats are normalised to `int`; `NaN` / `Infinity` are pruned (non-canonical)
- non-string dict keys are pruned
- unsupported value types are pruned

Reusable API (implemented in X.5.3.2):

```python
normalise_metadata(raw_metadata) -> CanonicalMetadata | None
```

`normalise_metadata()` is pass-agnostic and reusable by stage/transition (X.5.3.1),
trace (X.5.3.3), error (X.5.3.4), and serialisation (X.5.3.5) passes.

**Governance note:** metadata normalisation policy is centralised in
`chorais/scena/canonicalisation/metadata.py` and is a compatibility surface.

### 5.2 ID Normalisation

Canonical stage IDs follow the policy:

```
id = f"stage_{name}"
```

(Schema v1 policy.  Future versions may define a more compact or content-addressed ID.)

### 5.3 Origin Flattening

`CanonicalOrigin.source_type` is set to the **primary** origin type of the stage/transition:

- `"ast"` — no overlay or expansion applied
- `"overlay"` — at least one overlay was applied; most recent overlay is primary
- `"expansion"` — stage materialised via expansion
- `"inheritance"` — stage or transition field derived via inheritance

Where multiple origins apply, the highest-precedence source type in the order `expansion > overlay > inheritance > ast` is used.

### 5.4 Config Normalisation

`CanonicalStage.config` is normalised by sorting all keys lexicographically and applying §5.1 value normalisation recursively.

### 5.5 Non-Canonical Field Pruning

The following `ExpandedScena` / `ExpandedStage` fields are **not** carried into `CanonicalScena`:

- `ExpandedStage.origin.overlays` (expansion-internal list; flattened into `CanonicalOrigin`)
- `ExpandedStage.origin.expansions` (expansion-internal list; flattened into `CanonicalOrigin`)
- `ExpandedMetadata.errors` (expansion-phase errors; not part of canonical output)
- `ExpansionTraceEntry` raw detail keys that are expansion-engine-internal (see §6)

Pruning decisions must be emitted as trace events by the relevant normalisation pass.

---

## 6. Canonical Trace Requirements

Implemented by X.5.3.3 (`TraceNormalisationPass`).

The canonical trace is a governed reduction of the finalised expansion trace.
Canonical output is expressed as `tuple[CanonicalTraceEvent]` on
`CanonicalScena.trace`.

### Required canonical trace fields (per event)

| Field       | Type                | Notes                                                            |
|-------------|---------------------|------------------------------------------------------------------|
| `stage_id`  | `str`               | Canonical stage identifier (`stage_<name>`); fallback `stage_unknown` |
| `event`     | `str`               | Canonical event type (lowercase `snake_case`, registry-validated) |
| `timestamp` | `str`               | Canonical UTC ISO-8601 with millisecond precision (`...mmmZ`)      |
| `details`   | `dict[str, Any]`    | Canonical metadata payload via `normalise_metadata()`              |

### Event type registry

Canonical event type normalisation uses lowercase `snake_case` and validates
against the registry below (unknown values map to `unknown_event`):

- `stage_started`
- `stage_completed`
- `transition_fired`
- `error_raised`
- `overlay_application`
- `expansion_application`
- `inheritance_application`
- `metadata_resolution`
- `expansion_cycle_detected`
- `unknown_event`

### Timestamp normalisation

- Input timestamp sources are resolved in order:
    - `TraceEvent.details["timestamp"]`
    - `TraceEvent.semantic_context["timestamp"]`
    - fallback epoch (`1970-01-01T00:00:00.000Z`)
- All timestamps are converted to UTC and emitted as:

```text
YYYY-MM-DDTHH:MM:SS.mmmZ
```

- Microseconds are truncated to milliseconds.
- Offsets are normalised away by UTC conversion.

### Pruned expansion-internal trace fields

Canonical trace events carry only the four schema fields above.
Expansion-internal fields are flattened into `details` as governed keys and
everything else is pruned.

The following expansion fields are retained only inside canonical `details`:

- `overlay_name` → retain as `details.overlay_name` (governed field)
- `expansion_name` → retain as `details.expansion_name` (governed field)
- `target_stage` → retain as `details.target_stage` (used for stage ID resolution)
- `from_path`, `to_path` → retain as `details.from_path`, `details.to_path`

### Canonical ordering

Canonical trace events are sorted lexicographically by:

1. `stage_id`
2. `event`
3. `timestamp`

---

## 7. Canonical Serialisation Requirements

Implemented by X.5.3.5 (`SerialisationPass`).

Canonical serialisation format is **Canonical JSON** with strict, deterministic
formatting rules.

| Requirement          | Value                                                   |
|----------------------|---------------------------------------------------------|
| Format               | Canonical JSON                                          |
| Encoding             | UTF-8                                                   |
| BOM                  | Not allowed                                             |
| Key ordering         | Sorted (lexicographic, ascending)                       |
| Indentation          | 2 spaces                                                |
| Tabs                 | Not allowed                                             |
| Trailing whitespace  | Not allowed                                             |
| Trailing commas      | Not allowed                                             |
| String quoting       | Double quotes                                           |
| Slash escaping       | Forward slashes are not escaped                         |
| Boolean/null         | JSON `true` / `false` / `null`                          |
| Number formatting    | Deterministic decimal form; no scientific notation      |
| Non-canonical fields | Pruned before serialisation by earlier normalisation passes |

Number formatting policy:

- integers: emitted as integer literals
- floats: emitted in decimal notation with minimal precision
- floats with integral value (e.g. `2.0`) are emitted as `2`
- `NaN` / `Infinity` are invalid in canonical serialisation

Arrays and objects:

- arrays preserve canonical ordering from earlier passes
- arrays emit one element per line when non-empty
- objects emit one key/value per line
- object keys are always lexicographically sorted

Public API:

```python
serialise(canonical_scena: CanonicalScena) -> bytes
deserialise(data: bytes | str) -> CanonicalScena
```

Roundtrip guarantee:

```python
deserialise(serialise(canon)).to_dict() == canon.to_dict()
```

**Governance note:** serialisation format and rendering policy are
compatibility-controlled and implemented in
`chorais/scena/canonicalisation/serialisation.py`.

---

## 8. Canonical Hashing Requirements

Implemented by X.5.3.6 (`HashingPass`).

**Governance note:** hashing algorithm/scope/format are compatibility-controlled
and implemented in `chorais/scena/canonicalisation/hashing.py`.

### Hashing algorithm

| Property         | Value                                    |
|------------------|------------------------------------------|
| Algorithm        | SHA-256                                  |
| Input            | `serialise(canonical_scena_without_hash_field)` bytes (see §7) |
| Encoding         | UTF-8 (as produced by §7)               |
| Output           | Raw lowercase hex digest (64 chars)      |
| Stored field     | `CanonicalScena.hash`                     |

### Canonical hash format (X.5.3.10 clarification)

The canonical hash format is explicitly locked as:

- **raw lowercase SHA-256 hex digest**
- **exactly 64 hexadecimal characters**
- **no prefix** (for example, no `sha256:`)
- **no hash-version tag** in the field value

Example:

```json
{
    "hash": "3f786850e387550fdab836ed7e6dc881de23001b7f6f8c6d9b67b2e8b6f8e2c7"
}
```

Rejected alternative (recorded):

- `sha256:<digest>` and related version-tagged encodings were considered
    during design discussion and **rejected**.

Rationale:

- avoids double versioning (`schema_version` already governs schema compatibility)
- improves interoperability with common tooling expecting raw digest strings
- avoids parser ambiguity around prefix/tag handling
- keeps hashing pipeline and storage shape simpler
- reduces long-term drift risk across components and integrations

### Hashing scope

The canonical hash is computed over canonical serialisation bytes of the
canonical scena with the `hash` field cleared:

```python
hash_value = sha256(serialise(replace(canon, hash=""))).hexdigest()
```

### Hashing exclusions

The following are excluded from hash influence:

- `CanonicalScena.hash` itself
- runtime-only metadata not present in canonical schema
- environment-specific metadata
- non-canonical fields pruned by earlier passes

### Stability guarantees

- The hash must be identical across Python versions (3.10+)
- The hash must be identical across operating systems
- The hash must be identical across machine architectures
- Any change to hash **format** (prefix, casing, encoding, digest length),
  hash algorithm, scope, or exclusions requires GC approval and a
  schema/version-governance update
- Any hash-format change also requires regression-suite updates before merge

---

## 9. Compatibility Surface

Canonicalisation is a **governance-controlled compatibility surface**.

- **Schema version:** `1.0.0`
- **Breaking changes:** any change to field names, ordering rules, normalisation rules, serialisation format, hashing algorithm, or hash format is breaking
- **Non-breaking changes:** adding optional fields with `None` defaults; tightening validation for previously-undefined edge cases
- **Required approvals:** GC sign-off + session log decision entry + regression suite update
- **Version discovery:** `CanonicalScena.version` carries the scena's own semantic version; schema format version is tracked separately in session log and this document

Hash-format compatibility surface (governance-controlled):

- `CanonicalScena.hash` is raw lowercase SHA-256 hex (64 chars)
- no prefix/tag is permitted in canonical output
- no uppercase hex is permitted in canonical output
- any change requires GC approval + schema/version bump + regression updates

---

## 10. Drift-Prevention Hardening (X.5.3.11)

Canonicalisation includes fail-fast drift guards to detect unintended behaviour
changes before canonical output is emitted.

Implementation location:

- `chorais/scena/canonicalisation/drift_guard.py`

Drift checks include:

- ordering invariants (stages/transitions/trace/errors)
- metadata value-shape invariants
- serialisation byte-level invariants and top-level field set checks
- hash format and hash recomputation invariants

On drift detection:

- canonical output error is appended with code `CANONICAL_DRIFT_DETECTED`
- pipeline fails fast via `ScenaCanonicalisationError`

These guards are governance-controlled and are part of pre-regression hardening
for X.5.3.7.

---

## 11. Deprecated Entry Points

The following entry point is deprecated as of X.5.3.0 and must not be used in production code:

| Deprecated                          | Replacement                              |
|-------------------------------------|------------------------------------------|
| `CanonicalScena.from_expanded(expanded)` | `canonicalise(expanded)` from `chorais.scena.canonicalisation.api` |

The `from_expanded()` placeholder remains in `chorais/scena/canonical.py` for test compatibility with X.5.0.4 tests until those tests are migrated in X.5.3.7.

---

## 12. Sub-Ticket Delegation

This document defines the architecture.  Implementation is delegated as follows:

| Ticket  | Responsibility                        | References this doc   |
|---------|---------------------------------------|-----------------------|
| X.5.3.1 | Stage & Transition Normalisation      | §3.2, §3.3, §4.1, §4.2, §5.2, §5.4 |
| X.5.3.2 | Metadata Normalisation                | §3.4, §4.3, §5.1, §5.5 |
| X.5.3.3 | Trace Normalisation                   | §6, Trace Minimum Contract |
| X.5.3.4 | Error Normalisation                   | §4.5                  |
| X.5.3.5 | Serialisation Format                  | §7                    |
| X.5.3.6 | Hashing Contract                      | §8                    |
| X.5.3.10 | Hash Version-Tag Governance Clarification | §8, §9             |
| X.5.3.11 | Drift-Prevention Audit & Hardening   | §4–§10               |
| X.5.3.7 | Regression Suite                      | §3–§9, X.5.2.9        |

---

## 13. Regression Governance Gate (X.5.3.7)

Canonicalisation regression is a governance-controlled release gate.

Required artifacts:

- golden snapshots for canonical scena, metadata, trace, errors, serialisation, and hash
- drift-detection assertions for ordering/metadata/serialisation/hash invariants
- deterministic full-pipeline tests (`ExpandedScena -> CanonicalScena -> serialise -> hash`)

Required CI matrix:

- OS: Linux, macOS, Windows
- Python: 3.10, 3.11, 3.12

Governance policy:

- any canonicalisation-affecting PR must pass the X.5.3.7 regression suite
- any snapshot or expected-hash update requires GC review sign-off
- any compatibility-surface change requires schema/version governance update
- schema version bump PRs must include updated snapshots and matrix-pass evidence
