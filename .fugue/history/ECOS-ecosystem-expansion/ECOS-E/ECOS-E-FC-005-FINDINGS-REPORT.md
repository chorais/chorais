# ECOS-E-FC-005 — Findings Report

**Work Unit:** ECOS-E-FC-005 — Execution Memory Boundary Assessment
**Deliverable:** Final Determination (DEL-5) + Investigations INV-005-1, INV-005-2
**Tranche:** ECOS-E
**Classification:** Assessment — final determination is advisory; closure is an authority act
**Authority:** figurativelycthulhu (closure reserved)

Companion reports: Execution Memory (F-1), Provider Memory (F-2), Boundary
(F-3), Ownership (F-4), Duplication (F-5), Bridge (F-6).

---

## INV-005-1 — Execution Context Carriage

Full identity inventory and carriage status:

| Identity | Exists? | Deterministic? | Execution-unique? | Survives replay? | Reaches provider memory? |
|---|---|---|---|---|---|
| `request_id` (ExecutionContext, uuid4) | ✅ | No — random per construction | **Yes** | No — new per run | ❌ Never |
| `correlation_id` (PersonaRuntimeContext) | ✅ | **Yes** (uuid5: persona + governance profile + payload + memory handles) | No — identical runs collide by design | Yes — deterministically identical | ❌ Never |
| `trace_id` | ✅ | Yes (uuid5 of correlation + build counter) | No — build-order derived | Conditionally (same build order → same) | ❌ Never |
| `persona_id` | ✅ | Yes (stable identity) | No — identifies the actor | Yes | ⚠️ Only as a labelling field in writeback dicts, not as identity |
| `assembly_id` (`name@version`) | ✅ | Yes (deterministic per assembly) | No | Yes | ❌ Never |
| `execution_id` / `trace_id` legacy compat | ✅ | Legacy mirrors | — | — | ❌ Never |
| Runtime handles (`memory_bindings`, `initial_memory_handles`) | ✅ | Binding-derived | Binding-scoped | Yes | ❌ Never (governance-level only) |

**Answer:** execution identity is already available for persistence —
`request_id` is execution-unique, `correlation_id` is replay-deterministic,
and the provider entry surface (`MemoryEntry.metadata`) is structurally
ready to carry it — but **no identity currently reaches provider memory**
through any path. The carriage mechanism is missing, not the identity.

## INV-005-2 — Memory Family Separation

Candidate relationships evaluated against the evidence:

| Candidate | Assessment |
|---|---|
| **Merged** | ❌ Rejected by evidence. The families have different lifetimes (execution vs substrate), different governance (declaration-level vs per-scope enforcer), different identity models, and different consumers (persona/scena path vs stage executor/predicate evaluation). Merging would collapse a real two-step isolation gradient (Boundary Report). |
| **Strictly separated** | ❌ Rejected by evidence. The platform's own design already bridges them (writeback/retrieval are intentional cross-family code paths), memory rules explicitly span both, and FC-003B wires declaration config into Family B retrieval from the persona path. Total separation would discard working, validated machinery. |
| **Bridged** | ✅ **Evidence-supported.** The attempted bridge is real and intentional (Bridge Report); its two working hops are provider-validated; its broken hops are bounded, repairable defects (F-8A-1 + payload-shape divergence + stubbed persistent queue) and one absent bridge (Family A → B). Bridging preserves each family's strengths. |
| **Layered** | ✅ **Evidence-supported as the accurate description of what exists.** The two families are observably two layers of one memory concept: a runtime-resident working layer over a storage-backed persistent layer. The E:8B gradient finding (execution-private → process-resident → substrate-persistent) is precisely a layering. |

**Determination:** the evidence supports **"two cooperating layers of a
single memory system"** — currently operating as two unconnected systems
in practice (the bridge is broken and one family has none), but designed
and partially built as layers. The correct target relationship is
**layered-and-bridged**; the correct current-reality description is
**layered-and-disconnected**.

## SEP-1…SEP-5 — Separation Evaluation

| ID | Requirement | Result |
|---|---|---|
| SEP-1 | One-system hypothesis evaluated | ✅ Supported **as layers** — one memory concept, two layers; unsupported as "one system" in the operational sense (no working connection) |
| SEP-2 | Two-system hypothesis evaluated | ✅ Supported as **current operational reality** (no working bridge); unsupported as design intent (the bridge exists in code and is intentional) |
| SEP-3 | Separation benefits documented | ✅ Determinism (private buffer), isolation granularity (run-private vs deployment), governance fit (per-layer), provider independence |
| SEP-4 | Separation costs documented | ✅ No persistence for governed execution memory; unattributed provider records; no lifecycle owner; duplicated-but-shape-divergent representations; the E:8B cross-execution overwrite risk lives exactly at the unbridged seam |
| SEP-5 | Recommendation produced | ✅ Preserve the layering; repair and complete the bridge; attribute records with existing identity carriers (advisory) |

## Final Determination (advisory)

**Does Chorais possess one memory system or two cooperating memory
systems?**

**Answer: one memory system, currently operating as two disconnected
layers.**

- Architecturally: **layers of one system** — shared concept (memory),
  shared rules plumbing (`MemoryRuleSet` spans both), shared declaration
  pathway (FC-003B reaches Family B from the persona path), intentional
  bridge code.
- Operationally: **two disconnected systems** — the writeback→provider hop
  is blocked (F-8A-1 + shape divergence), persistence is stubbed, the
  stage-executor family has no bridge at all, and no component owns the
  boundary.

**What architectural relationship should exist between them?**

Layered-and-bridged, with the bridge made to work and owned:

1. **Preserve the layering** — the lifetime, governance, and isolation
   differences are real and useful (SEP-3).
2. **Repair the persona/scena bridge** — two bounded defects at one hop
   (positional context per F-8A-1; payload-shape divergence) plus the
   stubbed persistent queue; repair authority: E:8E / authority.
3. **Decide the stage-executor bridge** — a design decision, not a repair:
   whether governed execution memory should persist through Family B
   (natural consumer: authority / E:8C topology).
4. **Attribute memory** — carry execution identity into provider records
   via the existing `MemoryEntry.metadata` carrier using existing identity
   (`request_id` for uniqueness, `correlation_id` for replay
   determinism); this converts accidental duplication into controlled
   duplication (Duplication Report) and closes the ownership gap
   (Ownership Report).

## Success Criteria Check

The programme can now answer, through evidence:

- What execution memory is → Execution Memory Report
- What provider memory is → Provider Memory Report
- Whether they are distinct → Boundary Report (two-step gradient) + SEP-1/2
- Whether they should remain distinct → Yes, as layers (SEP-5, INV-005-2)
- How they interact → Bridge Report (real, intentional, partially implemented, insufficient)
- Whether duplication between them is justified → Yes, controlled; current form is drift (Duplication Report)

## Acceptance Matrix — Complete

| ID | Status | Evidence |
|---|---|---|
| MEM-1 | ✅ | Execution Memory Report |
| MEM-2 | ✅ | Provider Memory Report |
| MEM-3 | ✅ | Ownership Report |
| MEM-4 | ✅ | Identity tables (both reports + INV-005-1) |
| MEM-5 | ✅ | Boundary Report |
| BR-1…BR-4 | ✅ | Bridge Report inventory |
| BR-5 | ✅ | Bridge Report verdict |
| SEP-1…SEP-4 | ✅ | This report |
| SEP-5 | ✅ | This report + advisory recommendations |
| DEL-1…DEL-4 | ✅ | Boundary / Ownership / Bridge / Duplication reports |
| DEL-5 | ✅ | This report |

## Successor Inheritance

- **ECOS-E:8C** (composition/sharing): inherits the layered model, the
  bridge inventory, the ownership gap, and the two-namespace-family
  finding from E:8B.
- **ECOS-E:8D** (lifecycle/persistence): inherits BR-3 (persistence path
  absent/stubbed), the persistent-queue stub, and the identity/replay
  carriage facts (INV-005-1).
- **ECOS-E:8E** (operational behaviour): inherits the bounded repair scope
  at the bridge hop — F-8A-1 **plus** the payload-shape divergence plus
  the retrieval-transience decision — as the repair inventory.
- **ECOS-E:9**: inherits the layered-memory vocabulary and identity
  carriage findings relevant to capability negotiation surfaces.

**Contract state unchanged:** no implementation authority exercised; no
runtime, ADR, Chord, manifest, or scenario modifications; F-8A-1 remains
RECORDED (consumer ECOS-E:8E); closure and disposition remain authority
acts awaiting the Authority.
