# ECOS-E-8B — INV-8B-1 Investigation Report

**Work Unit:** ECOS-E:8B — Memory Scope & Segmentation
**Investigation:** INV-8B-1 — Memory Writeback Context
**Origin:** F-8A-1 (recorded, not repaired, consumer ECOS-E:8E)
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only; no repair, no runtime modification
**Authority:** figurativelycthulhu (closure reserved)

---

## Mandate

F-8A-1 observed:

```
memory_writeback()
    ↓
backend.write(entry, context)
    ↓
MemoryBackend.write(entry)
```

A context parameter is supplied but appears unconsumed. The commission
directs the concern to determine what `context` is, who creates it, who
supplies it, what fields it carries, who consumes it, and whether any
backend has ever consumed it — then to determine whether `context`
represents a segmentation concern (execution / scena / namespace / space /
lane / ownership identity) and whether it is:

**Historical Drift** — or — **An Unconsumed Segmentation Surface**

The burden is evidence, not assumptions.

---

## INV-1 — memory_writeback context traced

`chorais/memory/runtime.py` (`memory_writeback`) contains two call sites,
both passing `context` positionally:

- Persistent path (~L146): `backend.write(entry, context)`
- Rolling path (~L153): `backend.write(entry, context)`

Upstream call sites (who supplies the execution flow into `memory_writeback`):

| Call site | File | Line |
|---|---|---|
| `PersonaExecutor._write_memory` | `chorais/runtime/persona_executor.py` | L325–329 |
| `MemoryInvocationEngine.write_from_node` | `chorais/runtime/scena_invocation.py` | L665–666 |

Retrieval call sites for the same family:
`PersonaExecutor._retrieve_memory` (L293–297),
`MemoryInvocationEngine.read_for_node` (L576–577).

**Result:** trace complete. The `context` argument is the `ExecutionContext`
flowing through persona/scena execution.

## INV-2 — Context creator identified

`ExecutionContext` is constructed once per execution
(`chorais/runtime/context.py`, factory ~L678–716):

- `request_id` — `uuid.uuid4()` — **unique per execution**
- `timestamp` — construction time
- `assembly_id` — `"{ir.name}@{ir.version}"` when an assembly is present
- `persona_id`, `cluster_id` — carried identity

Sub-contexts are attached during construction, including `scena_context`,
`provider_context`, and `memory_context`.

**Result:** creator identified — the runtime execution bootstrap.

## INV-3 — Context fields documented

`ExecutionContext` (`chorais/runtime/context.py` L452–498):

| Group | Fields |
|---|---|
| Immutable identity | `request_id`, `timestamp`, `persona_id`, `cluster_id`, `assembly_id` |
| Mutable execution state | `execution_flags`, `memory_state`, `safety_state`, `provider_info`, `logs`, `metadata` |
| Sub-contexts | `scena_context`, `provider_context`, `memory_context`, `safety_context`, `token_budget_context`, `runtime_state`, `registry`, `registry_hub` |
| Legacy compatibility | `execution_id`, `trace_id` |

`MemoryContext` (the memory sub-context): `memory_backend`,
`retrieval_config`, `write_policy` (`"append"`), `active_backend_name`,
`memory_stats`, `memory_declarations`.

**Segmentation-relevant observation:** the context *contains* candidate
segmentation identities — `request_id` (execution-unique), `assembly_id`
(assembly-scoped), `scena_context` (scena-scoped) — but none of them reach
a memory entry. `MemoryEntry` carries `id, text, source, timestamp,
metadata` only; execution identity appears in no memory write.

## INV-4 — Context consumer analysis completed

Consumption analysis across the memory family:

1. **All accepted backends are context-free.** Every E:8A-validated backend
   (SQLite, Redis, Qdrant) plus `in_memory` and `faiss` implement the
   `MemoryBackend` protocol (`chorais/memory/backend.py`):
   `retrieve(query, *, top_k, filters)` / `write(entry)`. There is no
   context parameter to consume.
2. **The memory-runtime entry point is context-free.** `MemoryContext.write`
   (`chorais/runtime/context.py` ~L436) calls `backend.write(entry)` without
   context.
3. **The positional `(entry, context)` shape matches only the legacy
   `MemoryAdapter` ABC** (`chorais/memory/adapter.py`; docstring L60–65
   documents the 3-arg shape: `retrieve(query, context)`, `embed(text,
   context)`, `write(entry, context)`).
4. **The only two real `MemoryAdapter` implementations consume nothing:**
   - `_CliMemoryBackend.write` — `chorais/cli/runtime_cli.py` L131: `del entry, context`
   - `_IntegrationMemoryBackend.write` — `chorais/cli/exec_scena.py` L62: `del entry, context`
5. **The only caller passing context positionally is `memory_writeback`
   itself** — against `MemoryBackend` backends it raises `TypeError`,
   wrapped as `MemoryWritebackError` (= F-8A-1).
6. **Contrast — context IS consumed meaningfully elsewhere.** The
   stage-executor memory surface (`chorais/runtime/memory_adapter.py`)
   carries `PersonaRuntimeContext` through every operation and consumes it
   in governance validation (`DefaultMemoryGovernanceEnforcer.validate_request`:
   scope allowlist/denylist, per-scope operation permissions, retention
   flags, rate limits from `context.governanceMetadata`).

**Result:** no `MemoryBackend` has ever consumed `memory_writeback`'s
context; the only legacy adapters explicitly discard it.

## INV-5 — Verdict: Historical Drift

**Determination: `context` in `memory_writeback → backend.write(entry,
context)` is Historical Drift.**

Evidence basis:

- The `(entry, context)` positional shape is the legacy `MemoryAdapter` ABC
  contract, written before the context-free `MemoryBackend` protocol became
  the accepted family surface.
- No backend in the history of either family has consumed the context.
- The current platform's segmentation need is real, but it is **not served
  by this parameter and never was** — it is served by the *stage-executor
  scope model*, which already implements declared scopes, governance
  validation, and scope-keyed storage against `PersonaRuntimeContext`.

**However — the segmentation question is live, not moot.** The investigation
found that a functioning, declared, governed segmentation surface already
exists in the platform (stage-executor scopes: `short_term`, `long_term`,
`persona`, `session`, bound via `capability_profile.memory_scopes` →
`_bind_memory_scopes`, enforced per-scope by governance metadata), while
the persona/scena memory-runtime surface has **no execution, scena, or
namespace identity in its writes at all**. The drift is therefore not a
missing-segmentation defect inside `memory_writeback`; it is a divergence
between two memory families:

| Surface | Context | Segmentation | Governance |
|---|---|---|---|
| Persona/scena memory runtime (`chorais/memory/*`) | ExecutionContext present, unused | **None** — entries carry no scope/namespace/execution identity | Declaration-level only |
| Stage executor (`chorais/runtime/memory_adapter.py`) | PersonaRuntimeContext consumed | Declared scopes, scope-keyed storage | Per-scope governance validation |

### Segmentation assessment (commission second question)

Whether `context` represents a segmentation surface — answered by
decomposition:

- **Execution Identity:** exists in `ExecutionContext.request_id` (unique
  per execution); never reaches a memory entry. *Unconsumed.*
- **Scena Identity:** exists in `scena_context`; never reaches a memory
  entry. *Unconsumed.*
- **Namespace Identity:** served de-facto by declaration configuration
  (Redis `prefix`, Qdrant `collection`, SQLite db file) — see the E:8B
  Namespace Report. *Consumed at configuration level, not at entry level.*
- **Memory Space Identity:** per AE-6 (closed, ECOS-E:7), Space = Provider
  Declaration — i.e. the declaration/config boundary, consistent with the
  de-facto namespace finding.
- **Lane Identity / Ownership Information:** no lane or ownership concept
  exists in either family today.

### Disposition recommendation (advisory; repair authority is E:8E/Authority)

- F-8A-1 remains RECORDED; repair is not authorised under E:8B.
- The eventual repair decision (drop the positional context from
  `memory_writeback` vs forward it into entry metadata as segmentation
  identity) is an E:8E-consumer question with E:8C relevance: if successor
  stages adopt execution/scena scoping, `request_id` / `scena_context` are
  the natural identity sources, and entry `metadata` is the natural carrier
  that requires no backend signature change.

---

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| INV-1 | memory_writeback context traced | ✅ Both call sites + upstream sources traced |
| INV-2 | Context creator identified | ✅ Execution bootstrap (context.py factory) |
| INV-3 | Context fields documented | ✅ Full field table above |
| INV-4 | Context consumer analysis completed | ✅ No consumer, ever; legacy adapters discard it |
| INV-5 | Historical Drift vs Segmentation Surface determined | ✅ **Historical Drift** — with live segmentation divergence finding |

## Evidence

- Probe suite: `tests/unit/test_ecose8b_memory_scope_probes.py` — 12/12 pass
  (`tests/results/ECOS/ECOS-E/ECOS-E-8B-memory-scope-probes.log`, junit xml alongside)
- Static trace evidence inline above (file + line references).

**Contract state unchanged:** no implementation authority exercised; no
runtime, ADR, Chord, manifest, or scenario modifications; F-8A-1 remains
RECORDED (consumer ECOS-E:8E); closure and disposition remain authority
acts awaiting the Authority.
