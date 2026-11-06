# ECOS-E-8B — Topology Recommendations

**Work Unit:** ECOS-E:8B — Memory Scope & Segmentation
**Deliverable:** Topology Recommendations + Ownership Model Findings (SCP-5, DEL-5)
**Tranche:** ECOS-E
**Classification:** Assessment — recommendations only; all adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Synthesises: Memory Scope Report, Memory Namespace Report, Shared Memory
Assessment, INV-8B-1 Investigation Report, and the 12-probe behavioural
suite (12/12 pass, `tests/results/ECOS/ECOS-E/ECOS-E-8B-memory-scope-probes.log`).

---

## Ownership Model Findings (SCP-5)

### Observed ownership today

| Layer | Owner (observed) | Basis |
|---|---|---|
| Requirements | Provider | FC-003A ownership model (normative) |
| Supplied values | Deployment | FC-003A ownership model (normative) |
| Admission/validation | Admission | FC-003A ownership model (normative) |
| Execution | Runtime | FC-003A ownership model (normative) |
| **Memory space** | **Deployment declaration** | E:8B finding — the namespace IS the declaration config |
| **Memory entry** | **Nobody** | E:8B finding — entries carry no owner, no execution identity |
| **Sharing** | **Nobody** | E:8B finding — implicit, undeclared, unowned (P-B5) |

The FC-003A ownership model extends cleanly to memory at the
deployment/declaration level, but stops there: **below the declaration,
memory is unowned**. No execution owns its writes; no scena owns its
spaces; no lane concept exists to own.

### Recommended ownership target (advisory)

- **Space ownership = declaration** (current reality, recommend formalised:
  the namespace is already de-facto the declaration config — Redis prefix /
  Qdrant collection / SQLite db — see Namespace Report).
- **Entry ownership = producing execution identity** — the identity exists
  (`ExecutionContext.request_id`, unique per execution; `scena_context` for
  scena-level) and the carrier exists (entry `metadata`), so entry
  attribution requires no architecture change (INV-8B-1).
- **Sharing ownership = declared** — where sharing is intended, it should
  be a named, declared surface (H-2 evidence case), giving read/write
  ownership rules a place to live, consistent with the stage-executor
  governance layer already proving per-scope enforcement works.

## Topology Recommendations

**R-1 — Execution isolation.** The evidence supports execution memory being
isolated by default (H-1): cross-execution visibility and overwrite are
probe-demonstrated risks. If adopted, the natural implementation seam is
entry `metadata` (execution/scena identity), not backend signature change.
Decision reserved to authority; natural consumers: E:8C (composition), E:8D
(lifecycle), E:8E (operational behaviour).

**R-2 — Namespace composition over replacement.** The two discovered
namespace families — substrate configuration partitions (per-deployment)
and the stage-executor purpose-scope vocabulary (per-lifetime) — are
orthogonal and should be *composed* in any adopted namespace model rather
than either replacing the other. The candidate Global→Shared→Scena→Execution
hierarchy is expressible on the accepted baseline but is currently
undeclared at every level; its adoption is a model decision (natural
consumer: E:8C).

**R-3 — Explicit sharing.** Sharing should become a declared, named surface
rather than the implicit default (H-2/H-3 evidence). Mechanics already
exist and are provider-validated; the gap is governance. Natural consumer:
E:8C.

**R-4 — Entry metadata as the segmentation carrier.** For any scena- or
execution-level segmentation adopted downstream, entry `metadata` is the
lowest-risk carrier: every validated provider already round-trips it, and
no backend signature or protocol change is required. (Corollary for E:8E:
the F-8A-1 repair decision — dropping `memory_writeback`'s positional
context vs forwarding it — should be evaluated against this same seam.)

**R-5 — Determinism note for replay consumers.** `PersonaRuntimeContext.
correlation_id` is deterministic (uuid5 over persona + governance profile +
payload + memory handles) and therefore cannot serve as a per-run
distinguisher; `trace_id` adds only a build counter. Any replay/lifecycle
work (E:8D) that needs execution-distinct memory identity must use
`ExecutionContext.request_id` or a new execution-unique surface, and should
note that identical-input reruns currently collide on memory keys by design.

**R-6 — Two-family distinction is authoritative.** The persona/scena memory
runtime (`chorais/memory/*`, context-free `MemoryBackend`) and the
stage-executor memory surface (`chorais/runtime/memory_adapter.py`,
scope-carrying protocols + governance enforcer) are distinct protocol
families with different segmentation capabilities. Any successor topology
model should name which family it governs; conflating them was the root of
the F-8A-1 drift (INV-8B-1: Historical Drift verdict).

## Successor Routing

| Successor | Inherits from E:8B |
|---|---|
| ECOS-E:8C (Composition & Sharing) | H-2/H-3 evidence; R-2/R-3; two-namespace-family finding; unowned-sharing facts |
| ECOS-E:8D (Lifecycle & Persistence) | R-5 (correlation_id determinism); substrate namespace semantics; entry-metadata carrier |
| ECOS-E:8E (Operational Behaviour) | INV-8B-1 verdict (Historical Drift) + R-4 (repair seam guidance); F-8A-1 remains RECORDED |
| ECOS-E:9 / E:10 | Entry attribution facts; declaration-as-namespace finding |

## Acceptance Matrix Coverage (Deliverables)

| ID | Requirement | Status |
|---|---|---|
| DEL-1 | Scope report produced | ✅ Memory Scope Report |
| DEL-2 | Namespace report produced | ✅ Memory Namespace Report |
| DEL-3 | Shared-memory report produced | ✅ Shared Memory Assessment |
| DEL-4 | Investigation report produced | ✅ INV-8B-1 Investigation Report |
| DEL-5 | Recommendations produced | ✅ This report |

**Contract state unchanged:** no implementation authority exercised; no
runtime, ADR, Chord, manifest, or scenario modifications; closure and
disposition remain authority acts awaiting the Authority.
