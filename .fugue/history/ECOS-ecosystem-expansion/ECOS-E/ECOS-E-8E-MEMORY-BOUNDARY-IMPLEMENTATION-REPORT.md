# ECOS-E:8E — Memory Boundary Implementation Report

Tranche: ECOS-E:8E (Memory Boundary Realisation and Lifecycle Implementation)
Area: E8E-1 (Memory Boundary Realisation) — BND-1…BND-5
Status: Advisory — awaiting authority closure
Normative authority: APS-MEM-001; PF-MEM-001…004; ADR-0107…0113 (unamended, unopened)

## 1. Question

Where does the Memory Boundary live, how is it invoked, what interfaces are
required, and what migration path exists?

## 2. Current-state evidence

- **No boundary exists as a distinct component.** Today, provider memory is
  reached through four parallel, uncoordinated paths:
  1. `memory_writeback` / `memory_retrieve` (`chorais/memory/runtime.py`
     L76–156) — call backends directly, with `TypeError` signature fallbacks
     (L105–107), bypassing the pipelines entirely.
  2. `MemoryRuntime` (`chorais/memory/memory_runtime.py` L89–443) — the
     disciplined path: `retrieve()` through `MemoryRetrievalPipeline`
     (L142–173), `write()` through `MemoryWritePipeline` (L175–207), plus
     duck-typed `write_json/read_json/search_json/delete_json` surfaces
     (L209–404) that bypass the pipelines.
  3. `MemoryInvocationEngine` (`chorais/runtime/scena_invocation.py`
     L550–683) — node-level wrapper that dual-routes: PersonaIR nodes fall
     through to the legacy `memory_retrieve`/`memory_writeback`; non-persona
     nodes use `MemoryRuntime` with per-node policy resolution.
  4. Family A `DefaultMemoryAdapter` (`chorais/runtime/memory_adapter.py`
     L116–262) — scope-keyed runtime storage, provider-adjacent but
     execution-private; never crosses into provider backends.
- **Proto-boundary components already exist inside the provider package:**
  `MemoryWritePipeline` ("the sole caller of `MemoryBackend.write`",
  `chorais/memory/write_pipeline.py` L5–6) enforces policy/capability/size
  before `backend.write(entry)` (L178–199); `MemoryRetrievalPipeline`
  (`chorais/memory/pipeline.py` L109–208) enforces embed/retrieve/score/rank/
  filter. Both accept `MemoryEntry`, both are context-free — but both live
  inside `chorais/memory/` (the Provider Memory package) and neither performs
  promotion, translation, or identity carriage.
- The claim "sole caller" is already contradicted in-repo: `MemoryRuntime`
  calls `backend.embed` directly (L140) and the JSON surfaces call backends
  duck-typed directly (L225–227, 265–267, 327–329, 379–381); the legacy
  runtime functions call backends directly (runtime.py L146, L153).

## 3. Determination

**BND-1 (assessed).** The boundary is realisable with no protocol change and
no provider modification, by promoting the existing pipelines from
"provider-package internals" to "provider-facing mechanics of the boundary"
and adding the missing boundary responsibilities above them.

**BND-2 (responsibilities mapped).**

| ADR-0110 responsibility | Owner under the implementation architecture |
|---|---|
| Promotion | `MemoryBoundary.promote()` |
| Persistence | `MemoryBoundary` → `MemoryRuntime.write()` (pipeline-gated) |
| Restoration | `MemoryBoundary.restore()` |
| Translation | `MemoryBoundary.translate_in()` / `translate_out()` |
| Replay support | `MemoryBoundary.restore(..., replay=True)` (deterministic-identity selection) |
| Identity carriage | `MemoryBoundary` stamps reserved metadata keys (ADR-0111) |
| Attribution | `MemoryBoundary` derives scoping labels + identity keys |

**BND-3 (translation ownership defined).** Translation lives exclusively in
the boundary (see Payload Shape Alignment Report). Provider pipelines and
backends accept only canonical `MemoryEntry`; legacy dict payloads are
translated at `translate_in()`, never inside providers.

**BND-4 (restoration ownership defined).** Restoration is boundary-owned:
`restore()` resolves the execution-private or space namespace, applies
governance re-validation (delegating to
`DefaultMemoryGovernanceEnforcer.validate_request`, `chorais/runtime/
memory_governance.py` L61–127), validates attribution (ADR-0113 Principle 4:
attribution + governance + valid space + reachable substrate), and returns
entries in Family A payload shape. Providers are never invoked for restore
decisions.

**BND-5 (promotion ownership defined).** Promotion is boundary-owned: all
Family A→Family B crossings route through `promote()`. The four current
direct-crossing paths are collapsed onto it (migration below).

## 4. Placement and invocation

- **Placement:** new module `chorais/memory_boundary.py` (top-level, sibling
  of `chorais/memory/` and `chorais/runtime/`). Rationale: APS-MEM-001 AP-7
  and the E:8E constraints C-3/C-4/C-5 make the boundary neither Family A nor
  Family B; placing it inside `chorais/memory/` would repeat the embedding
  defect ADR-0110 prohibits ("boundary concerns shall not remain embedded
  inside Provider Memory"). The existing pipelines remain physically in
  `chorais/memory/` (they are provider-side mechanics) but are invoked only
  by the boundary and `MemoryRuntime`.
- **Interfaces (canonical contract):**
  - `promote(payload, *, context, space, retention_hint=None) -> PromotionResult`
  - `restore(query, *, context, space, replay=False) -> list[MemoryEntry]`
  - `translate_in(raw: Mapping | MemoryEntry, *, context) -> MemoryEntry`
  - `translate_out(entry: MemoryEntry) -> Mapping` (Family A buffer shape)
  - `persist(entry, *, space) -> None` / `restore_snapshot(...)` for the
    execution persistence facility (Execution Persistence Report).
- **Invocation points after migration:** `MemoryInvocationEngine`
  (persona and node paths), `memory_writeback`/`memory_retrieve` (retained as
  thin delegates, or retired), and the execution persistence facility.

## 5. Migration path

1. Introduce `MemoryBoundary` with `translate_in/out` + identity stamping
   (no behaviour change; unit-testable in isolation).
2. Re-route `MemoryInvocationEngine.write_from_node`/`read_for_node` and the
   persona path through the boundary (F-8A-1 repair lands here — see F-8A-1
   Repair Report).
3. Retire the `persistent_queue` stub and the direct `backend.write(entry,
   context)` calls in `chorais/memory/runtime.py` (L146, L153).
4. Gate `MemoryRuntime` JSON surfaces through boundary validation (or mark
   them execution-persistence-only surfaces).
5. Family A `DefaultMemoryAdapter` remains untouched — it never crosses the
   boundary in the target model (ADR-0108; private execution memory).

## 6. Compliance

C-3 honoured (boundary is first-class, separately housed); C-4/C-8 honoured
(providers receive only canonical entries; zero protocol change required for
the boundary itself); C-5 honoured (semantics evaluated at the boundary);
C-7 honoured (execution persistence rides the boundary's persist/restore).
