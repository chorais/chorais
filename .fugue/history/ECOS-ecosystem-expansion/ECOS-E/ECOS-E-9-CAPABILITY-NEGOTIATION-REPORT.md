# ECOS-E:9 — Capability Negotiation Report

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

## Current state (evidence)

Negotiation does not exist (NEG-1, NEG-2, NEG-3):

- **Discovery:** `capabilities()` is advertised but dead — its only consumer
  is the write gate (`write_pipeline.py:218-225`), which reads
  `supports_write` (always `True`). Hub read paths exist
  (`get_capabilities_contract`, `get_memory_capabilities`,
  `execution/hub.py:2552-2564`) but nothing negotiates over them.
- **Matching:** `select_backend` (`memory/registry.py:204-214`) is exact-name
  lookup plus an optional `backend_kind` string check. No capability
  matching, scoring, or multi-candidate selection.
- **Fallback:** none anywhere. Every memory resolution path is single-name,
  fail-loud (`MemoryBackendNotFoundError`, `MemoryCapabilityError`). The
  only soft behaviours are accidental: the write gate's `supports_write`
  default-True, and the retrieval `TypeError` kwargs fallback
  (`memory/runtime.py:102-107`).
- **Requirements seam:** `configuration_requirements` (required/optional key
  lists, `base_registry.py:32-78`) is validated at admission against the
  adapter's own config snapshot — but **no production author exists** (the
  hub builder registers adapters without it), and it validates
  *configuration keys*, not capabilities.

## Determined negotiation model (NEG-4, NEG-5)

**Lifecycle: Discover → Match → Resolve → Fallback → Reject.**

### 1. Discover

Capability facts come from the projected registry view (Declaration
Report). Consumers read capabilities; providers never read consumers.

### 2. Match — three requirement strengths

| Strength | Meaning | Failure behaviour |
|---|---|---|
| `required` | Operation cannot proceed without it | Resolution fails loud (`MemoryCapabilityError` subclass) — no silent degradation |
| `preferred` | Consumer ranks candidates by it | Degrades to best available candidate; the shortfall is reported |
| `optional` | Consumer adapts behaviour if absent | No negotiation effect; consumer checks before use |

Requirement expression lives with the **consumer** at declaration or call
time — NOT in provider metadata. Providers advertise; consumers require.
(C-2: neither side learns anything about executions.)

### 3. Resolve

Selection remains **name-primary** (deterministic, auditable — matches
FC-003B posture): a resolved backend has its advertised capabilities
**verified against the consumer's requirements** at resolution time
(`MemoryRuntime._resolve` seam, `memory_runtime.py:410-416` — the existing
conformance check point). A `required` mismatch rejects; a `preferred`
mismatch resolves with a recorded shortfall.

### 4. Fallback

Fallback is **explicitly declared or it does not exist**. No ambient
fallback: a consumer that wants failover names a fallback chain (ordered
alternates) in its own declaration; the resolver walks it, verifying
requirements per candidate. This converts today's accidental soft
behaviours (default-True write gate, retrieval kwargs fallback) into
either fail-loud rejections or declared fallbacks — never silent
wrong-key reads (the `read_json` fallback hazard on Redis/Qdrant is the
cautionary case: an undeclared fallback returning another key's value).

### 5. Reject

Rejection is loud and diagnostic-coded (X7A namespace continuation):
`required` capability absent at resolution → typed error naming the
capability, the backend, and the requirement source. Silent no-ops are
prohibited (the `delete_json` silent no-op is the standing counter-example,
scheduled for removal under roadmap Phase 2).

### Continuity negotiation (NEG-4)

`continuity_class` and `durability_conditions` are negotiated like any
Class C fact: consumers whose continuity requirement exceeds a candidate's
declared class either reject (required) or record the shortfall
(preferred). `replay_survivable` is never negotiated provider-side — it is
derived from carriage (Boundary) + persistence (provider `continuity_class`)
and computed by the Boundary.

## Constraint compliance

- C-1: negotiation matches mechanics/facts, never redefines semantics.
- C-2: requirements and advertisements are both execution-blind.
- C-3: no protocol change needed for the negotiation model itself —
  `capabilities()` already carries the advertisement surface.
- C-4: required/preferred/optional plus explicit fallback makes absence a
  first-class, expressible state at every stage.
